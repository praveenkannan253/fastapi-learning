from app.core.database import SessionLocal
from fastapi.security import HTTPBearer,HTTPAuthorizationCredentials
from fastapi import Depends,HTTPException
from app.core.security import verify_access_token
from app.models.user import User
from sqlalchemy.orm import Session


bearer_scheme=HTTPBearer(auto_error=False)

def get_db():
    db=SessionLocal()

    try:
        yield db
    finally:
        db.close()
    

def get_current_token_payload(credentials:HTTPAuthorizationCredentials | None=Depends(bearer_scheme))->dict:
    if credentials is None:
        raise HTTPException(
            status_code=401,
            detail="Not authenticated",
            headers={"WWW-Authenticate":"Bearer"},
        )
    payload=verify_access_token(credentials.credentials)

    if payload is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired",
            headers={"WWW-Authenticate":"Bearer"}
        )
    return payload

def get_current_user(
        payload:dict=Depends(get_current_token_payload),
        db:Session=Depends(get_db),
)->User:
    user_id=payload.get("sub")

    user=db.query(User).filter(User.id == int(user_id)).first()

    if user is None:
        raise HTTPException(
            status_code=401,
            detail="User not Found",
            headers={"WWW-Authenticate":"Bearer"},
        )
    return user
    

    

