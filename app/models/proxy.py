from sqlalchemy import Column, Integer, String, DateTime, Boolean
from sqlalchemy.orm import relationship
from datetime import datetime, timezone
from app.db.database import Base

class Proxy(Base):
    __tablename__ = "proxies"

    proxy_id = Column(Integer, primary_key=True, index=True)
    proxy_name = Column(String(100), nullable=False)
    proxy_token_hash = Column(String(255), nullable=False)
    updated_datetime = Column(DateTime, default=datetime.now(timezone.utc), onupdate=datetime.now(timezone.utc))
    is_active = Column(Boolean, default=True)

    # Proxy to Logs connection
    logs = relationship("Log", back_populates="proxy")



