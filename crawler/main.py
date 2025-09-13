# 爬虫主入口
import argparse
import logging
import sys
from logging.handlers import RotatingFileHandler

from crawler.config.settings import settings
from crawler.scheduler.scheduler import Scheduler
from crawler.utils.database import init_db

# 配置日志
def setup_logging():
    """
    配置日志
    """
    log_level = getattr(logging, settings.LOG_LEVEL.upper())
    log_format = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    
    # 创建根日志记录器
    logger = logging.getLogger()
    logger.setLevel(log_level)
    
    # 清除现有的处理器
    for handler in logger.handlers:
        logger.removeHandler(handler)
    
    # 添加控制台处理器
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(logging.Formatter(log_format))
    logger.addHandler(console_handler)
    
    # 添加文件处理器（如果配置了日志文件）
    if settings.LOG_FILE:
        file_handler = RotatingFileHandler(
            settings.LOG_FILE,
            maxBytes=10 * 1024 * 1024,  # 10MB
            backupCount=5
        )
        file_handler.setFormatter(logging.Formatter(log_format))
        logger.addHandler(file_handler)


def main():
    """
    主函数
    """
    # 解析命令行参数
    parser = argparse.ArgumentParser(description='热搜爬虫')
    parser.add_argument('--init-db', action='store_true', help='初始化数据库')
    parser.add_argument('--run-once', action='store_true', help='运行一次所有爬虫后退出')
    parser.add_argument('--spider', type=str, help='指定运行的爬虫，多个爬虫用逗号分隔')
    args = parser.parse_args()
    
    # 配置日志
    setup_logging()
    logger = logging.getLogger(__name__)
    
    logger.info(f"启动 {settings.PROJECT_NAME} v{settings.PROJECT_VERSION}")
    
    # 初始化数据库
    if args.init_db:
        logger.info("初始化数据库")
        init_db()
    
    # 创建调度器
    scheduler = Scheduler()
    
    # 运行指定的爬虫
    if args.spider:
        spider_names = [name.strip() for name in args.spider.split(',')]
        logger.info(f"运行指定的爬虫: {', '.join(spider_names)}")
        
        for spider_name in spider_names:
            if spider_name in scheduler.spiders:
                scheduler.run_spider(spider_name)
            else:
                logger.error(f"爬虫 {spider_name} 不存在")
        
        return
    
    # 运行一次所有爬虫后退出
    if args.run_once:
        logger.info("运行一次所有爬虫")
        scheduler.run_all_spiders()
        return
    
    # 启动调度器
    logger.info("启动调度器")
    scheduler.start()


if __name__ == "__main__":
    main()