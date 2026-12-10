from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime, timezone
from app.db.database import Base

class Log(Base):
    __tablename__ = "logs"

    log_id = Column(Integer, primary_key=True, index=True)
    user_id = Column(String(10), ForeignKey("users.id"), nullable=False)
    project_id = Column(String(10), ForeignKey("projects.project_id"), nullable=False)

    proxy_id = Column(Integer, ForeignKey("proxies.proxy_id"), nullable=False)
    status_code = Column(Integer, nullable=False)
    status_text = Column(String(50))
    proxy_cost = Column(Float, default=0.0)
    created_date_time = Column(DateTime, default=datetime.now(timezone.utc))
    response_time = Column(Float)

    # Relationships (3 foreign keys, 3 relations)
    user = relationship("User", back_populates="logs")
    project = relationship("Project", back_populates="logs")
    proxy = relationship("Proxy", back_populates="logs")

