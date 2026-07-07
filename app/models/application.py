from sqlalchemy import Column, Integer, String, Date, Text, ForeignKey, column
from sqlalchemy.orm import relationship
from app.database import Base

class JobApplication(Base):
    __tablename__="job_applications"

    id = Column(Integer, primary_key=True, index=True)
    company = Column(String, nullable=False)
    role = Column(String, nullable=False)
    status = Column(String, nullable=False)
    date_applied = Column(Date, nullable=False)
    notes = Column(Text)

    user_id = Column(Integer, ForeignKey("users.id"))
    owner = relationship("User", back_populates="applications")