from unittest.mock import Mock, patch

import pytest
import requests

from ru.hse.OperationException import OperationException
from ru.hse.OperationResponse import OperationResponse as Response
from ru.hse.client.ApiClient import ApiClient
from ru.hse.client.Client import Client


def test_zero_session_and_logout():
    auth = Mock()
    auth.register.return_value = Response(Response.SUCCEED, 0)
    auth.logout.return_value = Response(Response.SUCCEED)
    client = Client(auth, Mock())
    account = client.register("user", "sample")
    auth.register.assert_called_once_with("user", "encoded_sample")
    assert account.active_session == 0
    assert client.logout(account)
    auth.logout.assert_called_once_with("user", 0)
    assert account.active_session is None
    assert account.get_balance().code == Response.NOT_LOGGED


@pytest.mark.parametrize("body", [None, "1", True, 0.5])
def test_bad_session_not_cached(body):
    auth = Mock()
    auth.login.return_value = Response(Response.SUCCEED, body)
    manager = Client(auth, Mock()).get_account_manager()
    assert manager.login("user", "sample") is None
    assert not manager.active_accounts
    assert manager.get_exceptions()[0].response.code == Response.INCORRECT_RESPONSE


def test_duplicate_registration():
    auth = Mock()
    auth.register.return_value = Response(Response.ALREADY_INITIATED)
    with pytest.raises(OperationException) as error:
        Client(auth, Mock()).register("user", "sample")
    assert error.value.response.code == Response.ALREADY_INITIATED


def test_unknown_logout_response():
    auth = Mock()
    auth.login.return_value = Response(Response.SUCCEED, 7)
    auth.logout.return_value = Response(99)
    manager = Client(auth, Mock()).get_account_manager()
    account = manager.login("user", "sample")
    assert not manager.logout(account)
    error = manager.get_exceptions()[0].response
    assert error.code == Response.INCORRECT_RESPONSE
    assert error.body.code == 99
    assert account.active_session == 7


@pytest.mark.parametrize("body", [None, "text|text", -3, 0, 12.5])
def test_response_round_trip(body):
    result = Response.from_string(Response(0, body).to_result_string())
    assert result.code == 0
    assert result.body == body
    assert type(result.body) is type(body)


def test_nested_response():
    result = Response.from_string("4|3|5|1|text")
    assert str(result) == "INCORRECT RESPONCE[UNDEFINED ERROR[text]]"
    assert result.to_result_string() == "4|3|5|1|text"


@pytest.mark.parametrize("value", ["", "-1", "0|1", "0|9|a", "0|2|!", "0|2|AAAA"])
def test_malformed_response(value):
    response = Response.from_string(value)
    assert response.code == Response.UNDEFINED_ERROR
    assert response.body == value


def test_withdraw_request():
    api = ApiClient("https://example.test/")
    with patch("requests.post") as post:
        post.return_value = Mock(text="2")
        result = api.withdraw("user", 0, 2.5)
        post.assert_called_once_with(
            "https://example.test/account/withdraw",
            json={"login": "user", "session": 0, "amount": 2.5},
            timeout=(3.05, 10),
        )
        assert result.code == Response.NOT_LOGGED


def test_request_timeout():
    with patch("requests.post", side_effect=requests.Timeout):
        response = ApiClient("https://example.test").get_balance("user", 3)
        assert response.code == Response.CONNECTION_ERROR


def test_ping():
    with patch("icmplib.ping") as ping:
        ping.return_value = Mock(is_alive=True)
        assert ApiClient("https://example.test").ping("example.test", 2)
        ping.assert_called_once_with(
            "example.test", count=2, timeout=2, privileged=False
        )


# Эталонные строки из ru.hse.OperationResponse.toResultString() в исходном JAR.
@pytest.mark.parametrize(
    "value, wire",
    [
        (
            1,
            "0|2|rO0ABXNyAA5qYXZhLmxhbmcuTG9uZzuL5JDMjyPfAgABSgAFdmFsdWV4cgAQamF2YS5sYW5nLk51bWJlcoaslR0LlOCLAgAAeHAAAAAAAAAAAQ==",
        ),
        (
            12.5,
            "0|2|rO0ABXNyABBqYXZhLmxhbmcuRG91YmxlgLPCSilr+wQCAAFEAAV2YWx1ZXhyABBqYXZhLmxhbmcuTnVtYmVyhqyVHQuU4IsCAAB4cEApAAAAAAAA",
        ),
    ],
)
def test_java_number(value, wire):
    assert Response(0, value).to_result_string() == wire
    assert Response.from_string(wire).body == value
