from sqlalchemy import inspect
from app.models.user import User

def test_database_tables_created(test_db):
    engine=test_db.kw["bind"]
    inspector=inspect(engine)
    tables=inspector.get_table_names()

    assert "users" in tables
    assert "conversations" in tables

def test_database_session_works(db_session):
    user=User(
        username="testUser",
        email="test@example.com",
        hashed_password="dummy_hash"
    )

    db_session.add(user)
    db_session.commit()
    db_session.refresh(user)

    assert user.id is not None
    assert user.username=="testUser"
