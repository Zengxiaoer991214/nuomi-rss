from typing import Optional
from datetime import datetime
from pydantic import BaseModel


class PlatformBase(BaseModel):
    """平台基础模型"""
    name: str
    display_name: str
    website: str
    logo: Optional[str] = None
    description: Optional[str] = None
    is_active: int = 1


class PlatformCreate(PlatformBase):
    """创建平台模型"""
    pass


class PlatformUpdate(PlatformBase):
    """更新平台模型"""
    name: Optional[str] = None
    display_name: Optional[str] = None
    website: Optional[str] = None


class PlatformInDBBase(PlatformBase):
    """数据库中的平台模型"""
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True


class PlatformInDB(PlatformInDBBase):
    """数据库中的完整平台模型"""
    pass


class PlatformResponse(PlatformInDBBase):
    """平台响应模型"""
    pass