# 爬虫配置文件
import os
from typing import Dict, List, Optional
from pydantic import BaseSettings

class CrawlerSettings(BaseSettings):
    """
    爬虫配置类，使用pydantic进行配置管理
    """
    # 基础配置
    PROJECT_NAME: str = "nuomi-crawler"
    PROJECT_VERSION: str = "0.1.0"
    
    # 爬虫运行配置
    CONCURRENT_REQUESTS: int = 16  # 并发请求数
    DOWNLOAD_DELAY: float = 1.0  # 下载延迟，单位秒
    RETRY_TIMES: int = 3  # 重试次数
    RETRY_HTTP_CODES: List[int] = [500, 502, 503, 504, 408, 429]  # 需要重试的HTTP状态码
    
    # 请求头配置
    DEFAULT_REQUEST_HEADERS: Dict[str, str] = {
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
        'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
    }
    
    # 数据库配置
    DATABASE_URL: str = "sqlite:///./crawler.db"  # 默认使用SQLite，可在环境变量中覆盖
    
    # Redis配置（用于分布式爬虫和任务队列）
    REDIS_HOST: str = "localhost"
    REDIS_PORT: int = 6379
    REDIS_DB: int = 0
    REDIS_PASSWORD: Optional[str] = None
    
    # 日志配置
    LOG_LEVEL: str = "INFO"  # 日志级别：DEBUG, INFO, WARNING, ERROR, CRITICAL
    LOG_FILE: Optional[str] = "crawler.log"  # 日志文件路径，None表示仅控制台输出
    
    # 平台配置
    PLATFORMS: Dict[str, Dict] = {
        "weibo": {
            "name": "微博",
            "enabled": True,
            "url": "https://s.weibo.com/top/summary",
            "interval": 30,  # 抓取间隔，单位分钟
        },
        "zhihu": {
            "name": "知乎",
            "enabled": True,
            "url": "https://www.zhihu.com/hot",
            "interval": 60,
        },
        "baidu": {
            "name": "百度",
            "enabled": True,
            "url": "https://top.baidu.com/board?tab=realtime",
            "interval": 30,
        },
        "toutiao": {
            "name": "今日头条",
            "enabled": True,
            "url": "https://www.toutiao.com/hot-event/hot-board/?origin=toutiao_pc",
            "interval": 45,
        },
        "douyin": {
            "name": "抖音",
            "enabled": True,
            "url": "https://www.douyin.com/hot",
            "interval": 60,
        },
    }
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = True

# 创建全局设置实例
settings = CrawlerSettings()