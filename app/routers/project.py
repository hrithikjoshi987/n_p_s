from fastapi import APIRouter, Depends, HTTPException, status
from app.schemas.project import ProjectCreate, ProjectResponse
from app.models.project import Project
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.oauth2 import get_current_user
from models.user import User
import secrets
from app.models.proxy import Proxy


router = APIRouter(prefix="/projects", tags=["Projects"])


@router.post("/", response_model=ProjectResponse)
def create_project(
    project: ProjectCreate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user) # This line will verify JWT token
):

    # 1. Role check = Only admin and managers can create projects
    if current_user["role"] == "developer":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only admin and managers can create projects."
        )

    # 2. Developer check = Check the developer is working under this manager
    dev = db.query(User).filter(User.id == project.dev_id, User.role == "developer")

    if not dev:
        raise HTTPException(
            status_code=404,
            detail="Developer Id is invalide"
        )

    if dev.manger_id != current_user["id"]:
        raise HTTPException(
            status_code=403,
            detail="You can assign projects only to the team members who report to you."
        )


    # Project unique key genration : 
    selected_proxy = db.query(Proxy).filter(Proxy.proxy_id == project.proxy_id).first()

    if not selected_proxy:
        raise HTTPException(
            status_code=404,
            detail="Unable to find selected proxy."
        )

    new_project = Project(
        name=project.name,
        project_domains=project.project_domains,
        manager_id=current_user["id"],
        dev_id=project.dev_id,
        proxy_type=project.proxy_type,
        
    )




    


