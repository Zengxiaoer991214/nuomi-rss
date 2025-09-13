from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.hot_search import HotSearch
from app.schemas.hot_search import HotSearchCreate, HotSearchResponse
from app.services.hot_search_service import get_hot_searches, get_hot_search_by_id

router = APIRouter()


@router.get("/", response_model=List[HotSearchResponse])
async def read_hot_searches(
    *,
    db: Session = Depends(get_db),
    platform: Optional[str] = Query(None, description="平台名称，如github, juejin, v2ex, zhihu, weibo"),
    skip: int = 0,
    limit: int = 100,
):
    """
    获取热搜列表，可按平台筛选
    """
    hot_searches = get_hot_searches(db, platform=platform, skip=skip, limit=limit)
    return hot_searches


@router.get("/{hot_search_id}", response_model=HotSearchResponse)
async def read_hot_search(
    *,
    db: Session = Depends(get_db),
    hot_search_id: int,
):
    """
    根据ID获取热搜详情
    """
    hot_search = get_hot_search_by_id(db, hot_search_id=hot_search_id)
    if not hot_search:
        raise HTTPException(status_code=404, detail="热搜不存在")
    return hot_search