"""Central API v1 router – registers all endpoint sub-routers."""
from fastapi import APIRouter

from app.api.v1.endpoints import auth, users, resumes, jobs, applications, outreach

api_router = APIRouter()

api_router.include_router(auth.router, prefix="/auth", tags=["Auth"])
api_router.include_router(users.router, prefix="/users", tags=["Users"])
api_router.include_router(resumes.router, prefix="/resumes", tags=["Resumes"])
api_router.include_router(jobs.router, prefix="/jobs", tags=["Jobs"])
api_router.include_router(applications.router, prefix="/applications", tags=["Applications"])
api_router.include_router(outreach.router, prefix="/outreach", tags=["Outreach"])
