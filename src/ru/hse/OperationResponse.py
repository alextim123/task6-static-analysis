from __future__ import annotations

import base64
import struct
from typing import ClassVar

# Заголовки ObjectOutputStream для чисел из HomeTask04Java.jar.
# После дескриптора класса идёт единственное поле value в big-endian.
_LONG = bytes.fromhex(
    "aced00057372000e6a6176612e6c616e672e4c6f6e673b8be490cc8f23df0200"
    "014a000576616c7565787200106a6176612e6c616e672e4e756d62657286ac95"
    "1d0b94e08b0200007870"
)
_DOUBLE = bytes.fromhex(
    "aced0005737200106a6176612e6c616e672e446f75626c6580b3c24a296bfb04"
    "02000144000576616c7565787200106a6176612e6c616e672e4e756d62657286"
    "ac951d0b94e08b0200007870"
)
_INTEGER = bytes.fromhex(
    "aced0005737200116a6176612e6c616e672e496e746567657212e2a0a4f78187"
    "3802000149000576616c7565787200106a6176612e6c616e672e4e756d626572"
    "86ac951d0b94e08b0200007870"
)


class OperationResponse:
    # Константы кодов
    SUCCEED = 0
    ALREADY_LOGGED = 1
    NOT_LOGGED = 2
    NO_USER_INCORRECT_PASSWORD = 3
    INCORRECT_RESPONSE = 4
    UNDEFINED_ERROR = 5
    INCORRECT_SESSION = 6
    NO_MONEY = 7
    ENCODING_ERROR = 8
    ALREADY_INITIATED = 9
    NULL_ARGUMENT = 10
    CONNECTION_ERROR = 11

    CONNECTION_ERROR_RESPONSE: ClassVar[OperationResponse]
    NOT_LOGGED_RESPONSE: ClassVar[OperationResponse]

    def __init__(self, code: int, body: object = None):
        self.code = code
        self.body = body

    def to_result_string(self) -> str:
        sb = str(self.code)
        if self.body is not None:
            if isinstance(self.body, OperationResponse):
                sb += "|3|" + self.body.to_result_string()
            elif isinstance(self.body, str):
                sb += "|1|" + self.body
            else:
                sb += "|2|" + self._response_to_string(self.body)
        return sb

    @classmethod
    def from_string(cls, string: str) -> OperationResponse:
        try:
            code_text, separator, payload = string.partition("|")
            code = int(code_text)
            if code < 0:
                raise ValueError("Negative response code")
            body = cls._parse_body(payload) if separator else None
            return cls(code, body)
        except (ValueError, RecursionError):
            return cls(cls.UNDEFINED_ERROR, string)

    @classmethod
    def _parse_body(cls, payload: str) -> object:
        mode, value = payload.split("|", 1)
        if mode == "1":
            return value
        if mode == "2":
            return cls._response_from_string(value)
        if mode == "3":
            return cls.from_string(value)
        raise ValueError("Unknown response mode")

    @classmethod
    def code_to_error_message(cls, code: int) -> str:
        messages = {
            cls.SUCCEED: "SUCCEED",
            cls.ALREADY_LOGGED: "ALREADY LOGGED OR REGISTERED",
            cls.NOT_LOGGED: "NOT LOGGED",
            cls.NO_USER_INCORRECT_PASSWORD: "INCORRECT PASSWORD OR NO SUCH USER",
            cls.INCORRECT_RESPONSE: "INCORRECT RESPONCE",
            cls.UNDEFINED_ERROR: "UNDEFINED ERROR",
            cls.INCORRECT_SESSION: "INCORRECT SESSION NUMBER",
            cls.NO_MONEY: "NOT ENOUGH MONEYS ON BALANCE",
            cls.ENCODING_ERROR: "ENCODING CANNOT BE MADE",
            cls.ALREADY_INITIATED: "ACCOUNT WAS ALREADY INITIATED",
            cls.NULL_ARGUMENT: "Null argument is prohibited",
            cls.CONNECTION_ERROR: "No connection to server",
        }
        return messages.get(code, f"CODE_{code}")

    def __str__(self) -> str:
        sb = self.code_to_error_message(self.code)
        if self.body is not None:
            sb += f"[{str(self.body)}]"
        return sb

    @staticmethod
    def _response_to_string(obj: object) -> str:
        if isinstance(obj, float):
            data = _DOUBLE + struct.pack(">d", obj)
        elif isinstance(obj, int) and not isinstance(obj, bool):
            data = _LONG + struct.pack(">q", obj)
        else:
            raise TypeError("Expected a session number or balance")
        return base64.b64encode(data).decode("ascii")

    @staticmethod
    def _response_from_string(string: str) -> int | float:
        data = base64.b64decode(string, validate=True)
        for header, fmt in ((_LONG, ">q"), (_DOUBLE, ">d"), (_INTEGER, ">i")):
            if data.startswith(header) and len(data) == len(header) + struct.calcsize(
                fmt
            ):
                return struct.unpack_from(fmt, data, len(header))[0]
        raise ValueError("Invalid Java number")


OperationResponse.NOT_LOGGED_RESPONSE = OperationResponse(OperationResponse.NOT_LOGGED)
OperationResponse.CONNECTION_ERROR_RESPONSE = OperationResponse(
    OperationResponse.CONNECTION_ERROR
)
