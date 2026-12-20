from fastapi import APIRouter,Depends,HTTPException,Query
from app.models.conversation import Conversation
from app.models.user import User
from app.core.dependencies import get_current_user,get_db
from sqlalchemy.orm import Session
from app.schemas.conversation import ConversationCreate,ConversationResponse

router = APIRouter(
    prefix="/conversations",
    tags=["Conversations"]
)

@router.post("/",response_model=ConversationResponse,status_code=201)
def create_conversation(
    conversation_data:ConversationCreate,
    db:Session=Depends(get_db),
    current_user:User=Depends(get_current_user)
):
    new_conversation=Conversation(
        title=conversation_data.title,
        user_id=current_user.id
    )

    db.add(new_conversation)
    db.commit()
    db.refresh(new_conversation)

    return new_conversation

@router.get("/",response_model=list[ConversationResponse])
def get_my_conversations(
    skip:int=Query(default=0,ge=0),
    limit:int=Query(default=10,ge=1,le=100),
    db:Session=Depends(get_db),
    current_user:User=Depends(get_current_user)
):
    conversations=db.query(Conversation).filter(
        Conversation.user_id==current_user.id
    ).offset(skip).limit(limit).all()

    return conversations

@router.get("/{conversation_id}",response_model=ConversationResponse)
def get_conversation(
    conversation_id:int,
    db:Session=Depends(get_db),
    current_user:User=Depends(get_current_user)
):
    conversation=db.query(Conversation).filter(
        Conversation.id==conversation_id,
        Conversation.user_id==current_user.id
    ).first()

    if conversation is None:
        raise HTTPException(
            status_code=404,
            detail="Conversation not found"
        )
    return conversation

@router.delete("/{conversation_id}",status_code=204)
def delete_conversation(
    conversation_id:int,
    db:Session=Depends(get_db),
    current_user:User=Depends(get_current_user)
):
    conversation=db.query(Conversation).filter(
        Conversation.id==conversation_id,
        Conversation.user_id==current_user.id
    ).first()

    if conversation is None:
        raise HTTPException(
            status_code=404,
            detail="Conversation not found"
        )
    db.delete(conversation)
    db.commit()
    

