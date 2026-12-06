from pydantic import BaseModel,Field,ConfigDict
from datetime import datetime

class ConversationCreate(BaseModel):
    title:str=Field(min_length=1,max_length=150)

class ConversationResponse(BaseModel):
    id:int
    user_id:int
    title:str
    created_at:datetime
    
    model_config=ConfigDict(from_attributes=True)
