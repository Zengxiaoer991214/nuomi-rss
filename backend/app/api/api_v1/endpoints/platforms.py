from typing import List
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.platform import PlatformResponse
from app.services.platform_service import get_platforms

router = APIRouter()


@router.get("/", response_model=List[PlatformResponse])
async def read_platforms(
    *,
    db: Session = Depends(get_db),
):
    """
    获取所有支持的平台列表
    """
    platforms = get_platforms(db)
    return platforms