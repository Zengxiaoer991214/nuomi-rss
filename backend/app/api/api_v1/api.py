from fastapi import APIRouter

from app.api.api_v1.endpoints import hot_search, platforms

api_router = APIRouter()

# 注册各个模块的路由
api_router.include_router(hot_search.router, prefix="/hot-search", tags=["热搜"])
api_router.include_router(platforms.router, prefix="/platforms", tags=["平台"])