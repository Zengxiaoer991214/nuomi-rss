from sqlalchemy import Column, Integer, String, DateTime, Text, ForeignKey, Index
from sqlalchemy.orm import relationship
from datetime import datetime

from app.core.database import Base


class Platform(Base):
    """平台模型"""
    __tablename__ = "platforms"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), unique=True, index=True, nullable=False, comment="平台名称")
    display_name = Column(String(100), nullable=False, comment="平台显示名称")
    website = Column(String(255), nullable=False, comment="平台网站")
    logo = Column(String(255), nullable=True, comment="平台logo")
    description = Column(Text, nullable=True, comment="平台描述")
    is_active = Column(Integer, default=1, nullable=False, comment="是否启用：0-禁用，1-启用")
    created_at = Column(DateTime, default=datetime.now, nullable=False, comment="创建时间")
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now, nullable=False, comment="更新时间")

    # 关联热搜数据
    hot_searches = relationship("HotSearch", back_populates="platform")


class HotSearch(Base):
    """热搜数据模型"""
    __tablename__ = "hot_searches"

    id = Column(Integer, primary_key=True, index=True)
    platform_id = Column(Integer, ForeignKey("platforms.id"), nullable=False, comment="平台ID")
    title = Column(String(255), nullable=False, comment="热搜标题")
    url = Column(String(512), nullable=False, comment="热搜链接")
    rank = Column(Integer, nullable=True, comment="排名")
    hot_value = Column(Integer, nullable=True, comment="热度值")
    description = Column(Text, nullable=True, comment="描述")
    created_at = Column(DateTime, default=datetime.now, nullable=False, comment="创建时间")
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now, nullable=False, comment="更新时间")

    # 关联平台
    platform = relationship("Platform", back_populates="hot_searches")

    # 创建索引
    __table_args__ = (
        Index("idx_platform_created", "platform_id", "created_at"),
        Index("idx_title_url", "title", "url"),
    )