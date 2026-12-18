from pydantic import BaseModel,Field,ConfigDict,field_validator
from datetime import datetime

class ConversationCreate(BaseModel):
    title:str=Field(min_length=1,max_length=150)

    @field_validator("title")
    @classmethod
    def validate_title(cls,value):
        value=value.strip()
        if not value:
            raise ValueError("Title cannot be empty or contain only spaces")
        return value

class ConversationResponse(BaseModel):
    id:int
    user_id:int
    title:str
    created_at:datetime
    
    model_config=ConfigDict(from_attributes=True)
