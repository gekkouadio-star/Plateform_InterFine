from sqlalchemy import Column, Integer, String

from backend.app.database.base import Base

class Document(Base):
    __tablename__ = "documents"

    id = Column(Integer, primary_key=True, index=True)

    file_name = Column(String)
    document_type = Column(String)
    file_path = Column(String)