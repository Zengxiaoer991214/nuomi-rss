from typing import List, Optional
from sqlalchemy.orm import Session

from app.models.hot_search import HotSearch, Platform


def get_hot_searches(
    db: Session, platform: Optional[str] = None, skip: int = 0, limit: int = 100
) -> List[HotSearch]:
    """
    获取热搜列表，可按平台筛选
    
    Args:
        db: 数据库会话
        platform: 平台名称
        skip: 跳过记录数
        limit: 返回记录数
        
    Returns:
        热搜列表
    """
    query = db.query(HotSearch).join(Platform)
    
    if platform:
        query = query.filter(Platform.name == platform)
    
    return query.order_by(HotSearch.created_at.desc()).offset(skip).limit(limit).all()


def get_hot_search_by_id(db: Session, hot_search_id: int) -> Optional[HotSearch]:
    """
    根据ID获取热搜详情
    
    Args:
        db: 数据库会话
        hot_search_id: 热搜ID
        
    Returns:
        热搜详情
    """
    return db.query(HotSearch).filter(HotSearch.id == hot_search_id).first()