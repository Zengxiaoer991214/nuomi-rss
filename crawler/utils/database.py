# 数据库工具
import logging
from datetime import datetime
from typing import Dict, List, Any, Optional

from sqlalchemy import create_engine, Column, Integer, String, DateTime, Text, Float, ForeignKey, desc
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship, Session

from crawler.config.settings import settings

logger = logging.getLogger(__name__)

# 创建数据库引擎
engine = create_engine(settings.DATABASE_URL)

# 创建会话工厂
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 创建基础模型类
Base = declarative_base()


class Platform(Base):
    """
    平台模型
    """
    __tablename__ = "platforms"
    
    id = Column(Integer, primary_key=True, index=True)
    code = Column(String(50), unique=True, index=True, nullable=False, comment="平台代码")
    name = Column(String(100), nullable=False, comment="平台名称")
    url = Column(String(255), nullable=True, comment="平台URL")
    description = Column(Text, nullable=True, comment="平台描述")
    is_active = Column(Integer, default=1, comment="是否启用，1-启用，0-禁用")
    created_at = Column(DateTime, default=datetime.now, comment="创建时间")
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now, comment="更新时间")
    
    # 关联热搜
    hot_searches = relationship("HotSearch", back_populates="platform")


class HotSearch(Base):
    """
    热搜模型
    """
    __tablename__ = "hot_searches"
    
    id = Column(Integer, primary_key=True, index=True)
    platform_id = Column(Integer, ForeignKey("platforms.id"), nullable=False, comment="平台ID")
    title = Column(String(255), nullable=False, comment="热搜标题")
    url = Column(String(512), nullable=True, comment="热搜链接")
    rank = Column(Integer, nullable=True, comment="排名")
    hot_value = Column(Float, nullable=True, comment="热度值")
    hot_value_format = Column(String(50), nullable=True, comment="格式化的热度值")
    category = Column(String(50), nullable=True, comment="分类")
    tag = Column(String(50), nullable=True, comment="标签")
    description = Column(Text, nullable=True, comment="描述")
    img_url = Column(String(512), nullable=True, comment="图片URL")
    crawl_time = Column(DateTime, nullable=False, comment="抓取时间")
    created_at = Column(DateTime, default=datetime.now, comment="创建时间")
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now, comment="更新时间")
    
    # 关联平台
    platform = relationship("Platform", back_populates="hot_searches")


def init_db():
    """
    初始化数据库
    创建表和初始数据
    """
    # 创建表
    Base.metadata.create_all(bind=engine)
    
    # 初始化平台数据
    db = SessionLocal()
    try:
        # 检查是否已有平台数据
        if db.query(Platform).count() == 0:
            # 添加平台数据
            platforms = [
                Platform(code="weibo", name="微博", url="https://s.weibo.com/top/summary"),
                Platform(code="zhihu", name="知乎", url="https://www.zhihu.com/hot"),
                Platform(code="baidu", name="百度", url="https://top.baidu.com/board?tab=realtime"),
                Platform(code="toutiao", name="今日头条", url="https://www.toutiao.com/hot-event/hot-board/"),
                Platform(code="douyin", name="抖音", url="https://www.douyin.com/hot"),
            ]
            db.add_all(platforms)
            db.commit()
            logger.info("初始化平台数据完成")
    except Exception as e:
        db.rollback()
        logger.error(f"初始化平台数据异常: {str(e)}")
    finally:
        db.close()


def get_db() -> Session:
    """
    获取数据库会话
    
    Returns:
        数据库会话
    """
    db = SessionLocal()
    try:
        return db
    finally:
        db.close()


def get_platform_by_code(db: Session, platform_code: str) -> Optional[Platform]:
    """
    根据平台代码获取平台
    
    Args:
        db: 数据库会话
        platform_code: 平台代码
        
    Returns:
        平台对象，如果不存在则返回None
    """
    return db.query(Platform).filter(Platform.code == platform_code).first()


def save_hot_search_items(items: List[Dict[str, Any]]):
    """
    保存热搜数据
    
    Args:
        items: 热搜数据列表
    """
    if not items:
        return
    
    db = SessionLocal()
    try:
        for item in items:
            platform_code = item.get("platform")
            if not platform_code:
                logger.warning(f"热搜数据缺少平台信息: {item}")
                continue
            
            # 获取平台
            platform = get_platform_by_code(db, platform_code)
            if not platform:
                logger.warning(f"平台不存在: {platform_code}")
                continue
            
            # 检查是否已存在相同的热搜
            title = item.get("title")
            crawl_time = datetime.fromisoformat(item.get("crawl_time")) if isinstance(item.get("crawl_time"), str) else item.get("crawl_time", datetime.now())
            
            existing = db.query(HotSearch).filter(
                HotSearch.platform_id == platform.id,
                HotSearch.title == title,
                HotSearch.crawl_time == crawl_time
            ).first()
            
            if existing:
                # 更新已存在的热搜
                for key, value in item.items():
                    if key not in ["platform", "crawl_time"] and hasattr(existing, key):
                        setattr(existing, key, value)
            else:
                # 创建新的热搜
                hot_search = HotSearch(
                    platform_id=platform.id,
                    title=item.get("title", ""),
                    url=item.get("url", ""),
                    rank=item.get("rank", 0),
                    hot_value=item.get("hot_value", 0),
                    hot_value_format=item.get("hot_value_format", ""),
                    category=item.get("category", ""),
                    tag=item.get("tag", ""),
                    description=item.get("description", ""),
                    img_url=item.get("img_url", ""),
                    crawl_time=crawl_time,
                )
                db.add(hot_search)
        
        db.commit()
        logger.info(f"保存 {len(items)} 条热搜数据成功")
    except Exception as e:
        db.rollback()
        logger.error(f"保存热搜数据异常: {str(e)}")
    finally:
        db.close()


def get_latest_hot_searches(platform_code: Optional[str] = None, limit: int = 50) -> List[Dict[str, Any]]:
    """
    获取最新的热搜数据
    
    Args:
        platform_code: 平台代码，如果为None则获取所有平台的热搜
        limit: 返回的数据条数
        
    Returns:
        热搜数据列表
    """
    db = SessionLocal()
    try:
        query = db.query(HotSearch).join(Platform)
        
        if platform_code:
            query = query.filter(Platform.code == platform_code)
        
        hot_searches = query.order_by(desc(HotSearch.crawl_time), HotSearch.rank).limit(limit).all()
        
        result = []
        for hs in hot_searches:
            result.append({
                "id": hs.id,
                "platform": hs.platform.code,
                "platform_name": hs.platform.name,
                "title": hs.title,
                "url": hs.url,
                "rank": hs.rank,
                "hot_value": hs.hot_value,
                "hot_value_format": hs.hot_value_format,
                "category": hs.category,
                "tag": hs.tag,
                "description": hs.description,
                "img_url": hs.img_url,
                "crawl_time": hs.crawl_time.isoformat(),
            })
        
        return result
    except Exception as e:
        logger.error(f"获取热搜数据异常: {str(e)}")
        return []
    finally:
        db.close()