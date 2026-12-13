import os
import shutil
import socket
import time
from pathlib import Path
from subprocess import PIPE, Popen, TimeoutExpired
from uuid import uuid4

import pytest

from ru.hse.client.Client import Client


def _wait_ready(process, log):
    # Порт открывается раньше, чем сервер начинает принимать запросы на /register.
    deadline = time.monotonic() + 15
    while time.monotonic() < deadline and process.poll() is None:
        if b"Server is running on" in log.read_bytes():
            return
        time.sleep(0.1)
    raise RuntimeError(log.read_text(errors="replace") or "Server startup failed")


@pytest.fixture(scope="module")
def server_for_tests(tmp_path_factory):
    server_url = os.getenv("SERVER_URL")
    if server_url:
        yield server_url
        return

    java = shutil.which("java")
    if not java:
        pytest.fail("Java is required for system tests")
    jar = Path(__file__).resolve().parents[4] / "server" / "HomeTask04Java.jar"
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        port = sock.getsockname()[1]
    workdir = tmp_path_factory.mktemp("server")
    log = workdir / "startup.log"
    with log.open("wb") as output, Popen(
        [java, "-jar", str(jar), str(port)],
        cwd=workdir,
        stdout=output,
        stdin=PIPE,
        text=True,
    ) as process:
        try:
            _wait_ready(process, log)
            yield f"http://127.0.0.1:{port}"
        finally:
            try:
                process.communicate("stop\n", timeout=5)
            except TimeoutExpired:
                process.kill()
                process.wait()


class TestServerClientSystem:
    @pytest.fixture(autouse=True)
    def setup_client(self, server_for_tests):
        self.client = Client(server_for_tests, None)

    def test_client_register_success(self):
        login = f"register_{uuid4().hex}"
        account = self.client.register(login, "somePassword")
        assert account is not None
        assert type(account.active_session) is int
        assert self.client.logout(account)

    def test_client_login_success(self):
        login = f"relogin_{uuid4().hex}"
        account = self.client.register(login, "somePassword")
        assert self.client.logout(account)
        account = self.client.login(login, "somePassword")
        assert account is not None
        assert type(account.active_session) is int
        assert self.client.logout(account)

    def test_balance_after_withdrawal(self):
        account = self.client.register(f"balance_{uuid4().hex}", "somePassword")
        assert self.client.deposit(account, 20.0) == 20.0
        assert self.client.withdraw(account, 7.5) == 12.5
        assert self.client.get_balance(account) == 12.5
        assert self.client.logout(account)
