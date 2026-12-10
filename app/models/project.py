from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, JSON
from sqlalchemy.orm import relationship
from datetime import datetime, timezone
from app.db.database import Base
from app.utils import generate_10_char_id

class Project(Base):
    __tablename__ = "projects"

    project_id = Column(String(10), primary_key=True, index=True, default=generate_10_char_id)
    name = Column(String(100), nullable=False)
    project_domains = Column(JSON)
    manager_id = Column(String(10), ForeignKey("users.id"), nullable=False)
    dev_id = Column(String(10), ForeignKey("users.id"), nullable=False)
    proxy_type = Column(String(50))
    request_limit = Column(Integer, default=0)
    proxy_token_hash = Column(String(255))
    created_date_time = Column(DateTime, default=datetime.now(timezone.utc))
    no_of_request_left = Column(Integer, default=0)

    # Relationships - Specifying exact foreign keys to avoid confusion
    project_manager = relationship("User", foreign_keys=[manager_id], back_populates="managed_projects")
    developer = relationship("User", foreign_keys=[dev_id], back_populates="developed_projects")
    
    # Project to Logs connection
    logs = relationship("Log", back_populates="project")