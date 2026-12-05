from datetime import datetime
from sqlalchemy import Integer,String,DateTime,func,ForeignKey
from sqlalchemy.orm import Mapped,mapped_column
from app.core.database import Base

class Conversation(Base):
    __tablename__="conversations"

    id:Mapped[int]=mapped_column(
        Integer,
        primary_key=True
    )

    user_id:Mapped[int]=mapped_column(
        Integer,
        ForeignKey("users.id",ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    title:Mapped[str]=mapped_column(
        String(150),
        nullable=False
    )

    created_at:Mapped[datetime]=mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )
