from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime


class ProjectBase(BaseModel):
    name: str
    project_domains: List[str]
    dev_id: str
    proxy_type: str
    request_limit: int = 1000
    proxy_id: int


class ProjectCreate(ProjectBase):
    pass


class ProjectResponse(ProjectBase):
    project_id: str
    manager_id: str
    proxy_token_hash: Optional[str] = None
    no_of_request_left: int
    created_date_time: datetime

    class Config:
        from_attributes = True



