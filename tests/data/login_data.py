from __future__ import annotations

from dataclasses import dataclass

from config.settings import Settings


@dataclass(frozen=True)
class LoginCredentials:
    email: str
    password: str


INVALID_CREDENTIALS = LoginCredentials(
    email="fake.email+automation@example.com",
    password="SomeStrongPassword123",
)


def load_valid_credentials(settings: Settings) -> LoginCredentials | None:
    if settings.user_email and settings.user_password:
        return LoginCredentials(settings.user_email, settings.user_password)
    return None
