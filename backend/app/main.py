from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings

# 创建FastAPI应用实例
app = FastAPI(
    title=settings.PROJECT_NAME,
    description=settings.PROJECT_DESCRIPTION,
    version=settings.PROJECT_VERSION,
    openapi_url=f"{settings.API_V1_STR}/openapi.json"
)

# 配置CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.BACKEND_CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 导入API路由
from app.api.api_v1.api import api_router

# 注册路由
app.include_router(api_router, prefix=settings.API_V1_STR)

# 健康检查接口
@app.get("/health")
async def health_check():
    return {"status": "ok"}

# 根路径重定向到API文档
@app.get("/", include_in_schema=False)
async def root():
    return {"message": "欢迎使用NuoMi热搜聚合API服务，访问 /docs 查看API文档"}