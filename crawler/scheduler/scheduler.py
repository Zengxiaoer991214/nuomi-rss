# 爬虫调度器
import importlib
import inspect
import logging
import os
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta
from typing import Dict, List, Type, Optional, Any

from crawler.config.settings import settings
from crawler.spiders.base import BaseSpider
from crawler.utils.database import save_hot_search_items

logger = logging.getLogger(__name__)

class Scheduler:
    """
    爬虫调度器
    负责管理和调度各个爬虫的运行
    """
    def __init__(self, spider_packages=['crawler.spiders']):
        """
        初始化调度器
        
        Args:
            spider_packages: 爬虫包路径列表，用于自动发现爬虫类
        """
        self.spiders: Dict[str, Type[BaseSpider]] = {}
        self.last_run_time: Dict[str, datetime] = {}
        self.running: bool = False
        self.thread_pool = ThreadPoolExecutor(max_workers=settings.CONCURRENT_REQUESTS)
        
        # 自动发现并加载爬虫类
        self._discover_spiders(spider_packages)
        
        logger.info(f"调度器初始化完成，发现 {len(self.spiders)} 个爬虫")
    
    def _discover_spiders(self, packages: List[str]):
        """
        自动发现并加载爬虫类
        
        Args:
            packages: 爬虫包路径列表
        """
        for package in packages:
            try:
                # 导入包
                package_module = importlib.import_module(package)
                package_path = os.path.dirname(package_module.__file__)
                
                # 遍历包中的模块
                for file in os.listdir(package_path):
                    if file.endswith('.py') and not file.startswith('__'):
                        module_name = file[:-3]  # 去掉.py后缀
                        module_path = f"{package}.{module_name}"
                        
                        try:
                            # 导入模块
                            module = importlib.import_module(module_path)
                            
                            # 查找模块中的爬虫类
                            for name, obj in inspect.getmembers(module):
                                if (inspect.isclass(obj) and 
                                    issubclass(obj, BaseSpider) and 
                                    obj != BaseSpider):
                                    # 注册爬虫类
                                    self.spiders[obj.name] = obj
                                    logger.info(f"发现爬虫: {obj.name} ({obj.platform})")
                        except Exception as e:
                            logger.error(f"加载模块 {module_path} 异常: {str(e)}")
            except Exception as e:
                logger.error(f"加载包 {package} 异常: {str(e)}")
    
    def run_spider(self, spider_name: str) -> List[Dict[str, Any]]:
        """
        运行指定的爬虫
        
        Args:
            spider_name: 爬虫名称
            
        Returns:
            爬虫抓取的数据列表
        """
        if spider_name not in self.spiders:
            logger.error(f"爬虫 {spider_name} 不存在")
            return []
        
        try:
            # 创建爬虫实例
            spider_class = self.spiders[spider_name]
            spider = spider_class()
            
            # 更新最后运行时间
            self.last_run_time[spider_name] = datetime.now()
            
            # 运行爬虫
            logger.info(f"开始运行爬虫: {spider_name}")
            items = spider.run()
            logger.info(f"爬虫 {spider_name} 运行完成，获取 {len(items)} 条数据")
            
            # 保存数据
            if items:
                save_hot_search_items(items)
            
            return items
        except Exception as e:
            logger.exception(f"运行爬虫 {spider_name} 异常: {str(e)}")
            return []
    
    def run_all_spiders(self):
        """
        运行所有爬虫
        """
        futures = []
        
        for spider_name in self.spiders:
            future = self.thread_pool.submit(self.run_spider, spider_name)
            futures.append(future)
        
        # 等待所有爬虫运行完成
        for future in futures:
            future.result()
    
    def should_run_spider(self, spider_name: str) -> bool:
        """
        判断是否应该运行爬虫
        
        Args:
            spider_name: 爬虫名称
            
        Returns:
            是否应该运行爬虫
        """
        if spider_name not in self.spiders:
            return False
        
        # 获取爬虫实例
        spider_class = self.spiders[spider_name]
        spider = spider_class()
        
        # 如果爬虫被禁用，则不运行
        if not spider.enabled:
            return False
        
        # 如果爬虫从未运行过，则运行
        if spider_name not in self.last_run_time:
            return True
        
        # 检查是否达到运行间隔
        last_time = self.last_run_time[spider_name]
        interval = timedelta(minutes=spider.interval)
        return datetime.now() - last_time >= interval
    
    def start(self):
        """
        启动调度器
        """
        if self.running:
            logger.warning("调度器已经在运行中")
            return
        
        self.running = True
        logger.info("调度器启动")
        
        try:
            while self.running:
                # 检查每个爬虫是否应该运行
                for spider_name in list(self.spiders.keys()):
                    if self.should_run_spider(spider_name):
                        # 提交到线程池运行
                        self.thread_pool.submit(self.run_spider, spider_name)
                
                # 休眠一段时间
                time.sleep(60)  # 每分钟检查一次
        except KeyboardInterrupt:
            logger.info("接收到中断信号，调度器停止")
            self.stop()
        except Exception as e:
            logger.exception(f"调度器运行异常: {str(e)}")
            self.stop()
    
    def stop(self):
        """
        停止调度器
        """
        if not self.running:
            return
        
        self.running = False
        self.thread_pool.shutdown(wait=True)
        logger.info("调度器已停止")