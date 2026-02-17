from sqlalchemy import create_engine, Column, Integer, String, Text
from sqlalchemy.orm import declarative_base, sessionmaker

engine = create_engine("sqlite:///mindmirror.db")
SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()

class Conversation(Base):
    __tablename__ = "conversations"

    id = Column(Integer, primary_key=True)
    speaker = Column(String)
    message = Column(Text)
    emotion = Column(String)

Base.metadata.create_all(engine)
