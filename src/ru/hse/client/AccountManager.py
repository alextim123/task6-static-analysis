from threading import Lock

from ru.hse.Account import Account
from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.IAuthorizationSource import IAuthorizationSource
from ru.hse.OperationException import OperationException
from ru.hse.OperationResponse import OperationResponse as Response


class AccountManager:
    def __init__(
        self, serv: IAuthorizationSource, server_accounts_data: IAccountDataSource
    ):
        self.accounts_lock = Lock()
        self.exceptions_lock = Lock()
        self.exceptions_list: list[OperationException] = []
        self.active_accounts: dict[str, Account] = {}
        self.init(serv, server_accounts_data)

    def init(
        self, auth_source: IAuthorizationSource, data_source: IAccountDataSource
    ) -> None:
        if hasattr(self, "server_auth_data"):
            raise OperationException(Response(Response.ALREADY_INITIATED))
        if auth_source is None or data_source is None:
            raise OperationException(Response(Response.NULL_ARGUMENT))
        self.server_auth_data = auth_source
        self.server_accounts_data = data_source

    @staticmethod
    def get_encoded_password(password: str | None = None) -> str | None:
        return f"encoded_{password}" if password else None

    def register(self, login: str, password: str) -> Account | None:
        return self._authenticate(login, password, register=True)

    def login(self, login: str, password: str) -> Account | None:
        return self._authenticate(login, password, register=False)

    def _authenticate(
        self, login: str, password: str, *, register: bool
    ) -> Account | None:
        encoded = self.get_encoded_password(password)
        if not login or encoded is None:
            self.register_exception(
                OperationException(Response(Response.NULL_ARGUMENT))
            )
            return None

        with self.accounts_lock:
            active = self.active_accounts.get(login)
            if active is not None:
                self._already_active(active, register)
                return None
            authenticate = self.call_register if register else self.call_login
            response = authenticate(login, encoded)
            return self._store_account(login, response)

    def _store_account(self, login: str, response: Response) -> Account | None:
        if response.code != Response.SUCCEED:
            self.register_exception(OperationException(response))
            return None
        account = response.body
        if not isinstance(account, Account):
            error = Response(Response.INCORRECT_RESPONSE, response)
            self.register_exception(OperationException(error))
            return None
        self.active_accounts[login] = account
        return account

    def _already_active(self, account: Account, register: bool) -> None:
        if register:
            error = Response(Response.ALREADY_INITIATED)
        else:
            error = Response(Response.ALREADY_LOGGED, account.active_session)
        self.register_exception(OperationException(error))

    def call_register(self, login: str, password: str) -> Response:
        response = self.server_auth_data.register(login, password)
        return self._session_response(login, response, (Response.ALREADY_INITIATED,))

    def call_login(self, login: str, password: str) -> Response:
        response = self.server_auth_data.login(login, password)
        return self._session_response(
            login,
            response,
            (Response.NO_USER_INCORRECT_PASSWORD, Response.ALREADY_LOGGED),
        )

    def _session_response(
        self, login: str, response: Response, expected_errors: tuple[int, ...]
    ) -> Response:
        if response.code in (
            Response.CONNECTION_ERROR,
            Response.UNDEFINED_ERROR,
            *expected_errors,
        ):
            return response
        session = response.body
        if (
            response.code != Response.SUCCEED
            or not isinstance(session, int)
            or isinstance(session, bool)
        ):
            return Response(Response.INCORRECT_RESPONSE, response)
        account = Account(login)
        account.active_session = session
        account.init_data_storage(self.server_accounts_data)
        return Response(Response.SUCCEED, account)

    def call_logout(self, account: Account) -> Response:
        session = account.get_active_session()
        # Сервер нумерует сессии с нуля, поэтому здесь важно сравнить с None.
        if session is None:
            return Response(Response.NOT_LOGGED)
        response = self.server_auth_data.logout(account.get_login(), session)
        if response.code in (
            Response.SUCCEED,
            Response.CONNECTION_ERROR,
            Response.UNDEFINED_ERROR,
            Response.NOT_LOGGED,
            Response.INCORRECT_SESSION,
        ):
            return response
        return Response(Response.INCORRECT_RESPONSE, response)

    def logout(self, account: Account) -> bool:
        if not account or not account.get_login():
            self.register_exception(
                OperationException(Response(Response.NULL_ARGUMENT))
            )
            return False
        login = account.get_login()
        with self.accounts_lock:
            active = self.active_accounts.get(login)
            if active is None:
                self.register_exception(
                    OperationException(Response(Response.NOT_LOGGED))
                )
                return False
            response = self.call_logout(active)
            if response.code != Response.SUCCEED:
                self.register_exception(OperationException(response))
                return False
            del self.active_accounts[login]
            active.active_session = None
            return True

    def register_exception(self, exception: OperationException) -> None:
        with self.exceptions_lock:
            self.exceptions_list.append(exception)

    def get_exceptions(self) -> list[OperationException]:
        with self.exceptions_lock:
            return self.exceptions_list.copy()
