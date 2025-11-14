from typing import TypedDict

class Address(TypedDict):
    host: str
    port: int | None