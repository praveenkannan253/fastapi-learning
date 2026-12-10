import pytest

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.core.database import Base

from app.models.user import User
from app.models.conversation import Conversation

from app.main import app
from fastapi.testclient import TestClient
from app.core.dependencies import get_db

@pytest.fixture
def test_db():
    engine=create_engine(
        "sqlite://",
        connect_args={"check_same_thread":False},
        poolclass=StaticPool
    )
    TestingSessionLocal=sessionmaker(
        bind=engine,
        autoflush=False,
        autocommit=False,
    )
    Base.metadata.create_all(bind=engine)
    yield TestingSessionLocal
    Base.metadata.drop_all(bind=engine)
    engine.dispose()

@pytest.fixture
def db_session(test_db):
    db=test_db()
    try:
        yield db
    finally:
        db.close()

@pytest.fixture
def client(test_db):

    original_overrides=app.dependency_overrides.copy()

    def override_get_db():
        db=test_db()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db]=override_get_db

    try:
        with TestClient(app) as test_client:
            yield test_client
    finally:
        app.dependency_overrides.clear()
        app.dependency_overrides.update(original_overrides)

@pytest.fixture
def alice(db_session):
    user=User(
        username="alice",
        email="alice@test.com",
        hashed_password="test_pashword_hash"
    )
    db_session.add(user)
    db_session.commit()
    db_session.refresh(user)

    return user

@pytest.fixture
def bob(db_session):
    user=User(
        username="bob",
        email="bob@test.com",
        hashed_password="test_pashword_hash"
    )
    db_session.add(user)
    db_session.commit()
    db_session.refresh(user)

    return user