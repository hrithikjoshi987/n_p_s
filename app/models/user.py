from sqlalchemy import Column, Integer, String, ForeignKey, Boolean, DateTime
from sqlalchemy.orm import relationship
from app.db.database import Base
from datetime import datetime, timezone
from app.utils import generate_10_char_id

class User(Base):
    __tablename__ = "users"

    # Column(Integer, primary_key=True, index=True)
    id = Column(String(10), primary_key=True, index=True, default=generate_10_char_id)
    manager_id = Column(String(10), ForeignKey("users.id"), nullable=True)
    name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, index=True, nullable=False)
    password_hash = Column(String(1000), nullable=False)
    role = Column(String(20), nullable=False) # 'admin', 'manager', 'developer'
    created_date_time = Column(DateTime, default=datetime.now(timezone.utc))
    admin_id = Column(String(10), ForeignKey("users.id"), nullable=True,index=True,)
    # 1. Self-referencing (Reporting Manager hierarchy)
    manager = relationship("User", remote_side=[id], backref="reportees")

    # 2. Projects connection (Manager aur Developer ke alag-alag connections)
    managed_projects = relationship("Project", foreign_keys="[Project.manager_id]", back_populates="project_manager")
    developed_projects = relationship("Project", foreign_keys="[Project.dev_id]", back_populates="developer")
    
    # 3. Logs connection (Ek user ne kitne logs banaye)
    logs = relationship("Log", back_populates="user")


    






