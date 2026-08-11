from pydantic import BaseModel


class PasswordRequest(BaseModel):
    password: str


class PasswordResponse(BaseModel):
    password_length: int
    entropy: float
    score: int
    strength: str
    has_uppercase: bool
    has_lowercase: bool
    has_numbers: bool
    has_symbols: bool
    warnings: list[str]
    suggestions: list[str]