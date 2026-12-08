
from app.core.security import hash_password, verify_password


def test_password_hashing():
    password = "Qwertyui!"

    hashed_password = hash_password(password)

    assert hashed_password != password


def test_correct_password_verification():
    password = "Qwertyui!"

    hashed_password = hash_password(password)

    assert verify_password(password, hashed_password) is True


def test_wrong_password_verification():
    password = "Qwertyui!"

    hashed_password = hash_password(password)

    assert verify_password("wrongpassword", hashed_password) is False
