from typing import List
from sqlalchemy.orm import Session

from app.models.hot_search import Platform


def get_platforms(db: Session) -> List[Platform]:
    """
    获取所有支持的平台列表
    
    Args:
        db: 数据库会话
        
    Returns:
        平台列表
    """
    return db.query(Platform).filter(Platform.is_active == 1).all()