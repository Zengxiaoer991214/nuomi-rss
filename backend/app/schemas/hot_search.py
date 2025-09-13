from typing import Optional
from datetime import datetime
from pydantic import BaseModel

from app.schemas.platform import PlatformResponse


class HotSearchBase(BaseModel):
    """热搜基础模型"""
    title: str
    url: str
    rank: Optional[int] = None
    hot_value: Optional[int] = None
    description: Optional[str] = None


class HotSearchCreate(HotSearchBase):
    """创建热搜模型"""
    platform_id: int


class HotSearchUpdate(HotSearchBase):
    """更新热搜模型"""
    platform_id: Optional[int] = None


class HotSearchInDBBase(HotSearchBase):
    """数据库中的热搜模型"""
    id: int
    platform_id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True


class HotSearchInDB(HotSearchInDBBase):
    """数据库中的完整热搜模型"""
    pass


class HotSearchResponse(HotSearchInDBBase):
    """热搜响应模型"""
    platform: Optional[PlatformResponse] = None