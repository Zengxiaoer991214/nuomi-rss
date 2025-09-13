# 爬虫基类
import logging
import time
from abc import ABC, abstractmethod
from datetime import datetime
from typing import Dict, List, Optional, Any, Union

import requests
from requests.exceptions import RequestException

from crawler.config.settings import settings

logger = logging.getLogger(__name__)

class BaseSpider(ABC):
    """
    爬虫基类，定义爬虫的基本行为和接口
    所有平台爬虫都应继承此类并实现相应方法
    """
    # 爬虫名称
    name: str = ""
    # 爬虫描述
    description: str = ""
    # 目标URL
    start_urls: List[str] = []
    # 平台标识
    platform: str = ""
    # 抓取间隔（分钟）
    interval: int = 60
    # 是否启用
    enabled: bool = True
    # 请求头
    headers: Dict[str, str] = settings.DEFAULT_REQUEST_HEADERS
    
    def __init__(self):
        """
        初始化爬虫实例
        """
        if not self.name:
            self.name = self.__class__.__name__
        
        # 从配置中加载平台特定设置
        if self.platform and self.platform in settings.PLATFORMS:
            platform_config = settings.PLATFORMS[self.platform]
            self.enabled = platform_config.get("enabled", True)
            self.interval = platform_config.get("interval", 60)
            if "url" in platform_config and not self.start_urls:
                self.start_urls = [platform_config["url"]]
        
        logger.info(f"初始化爬虫: {self.name} (平台: {self.platform})")
    
    def make_request(self, url: str, method: str = "GET", params: Optional[Dict] = None, 
                    data: Optional[Dict] = None, json: Optional[Dict] = None, 
                    headers: Optional[Dict] = None, timeout: int = 30, 
                    retry_times: int = None) -> Optional[requests.Response]:
        """
        发送HTTP请求并处理异常
        
        Args:
            url: 请求URL
            method: 请求方法，默认为GET
            params: URL参数
            data: 表单数据
            json: JSON数据
            headers: 请求头，如果为None则使用默认请求头
            timeout: 超时时间，单位秒
            retry_times: 重试次数，如果为None则使用配置中的重试次数
            
        Returns:
            requests.Response对象，请求失败返回None
        """
        if retry_times is None:
            retry_times = settings.RETRY_TIMES
        
        if headers is None:
            headers = self.headers
        
        for i in range(retry_times + 1):
            try:
                response = requests.request(
                    method=method.upper(),
                    url=url,
                    params=params,
                    data=data,
                    json=json,
                    headers=headers,
                    timeout=timeout
                )
                
                # 检查是否需要重试
                if response.status_code in settings.RETRY_HTTP_CODES and i < retry_times:
                    logger.warning(f"请求返回状态码 {response.status_code}，准备第 {i+1} 次重试: {url}")
                    time.sleep(settings.DOWNLOAD_DELAY * (i + 1))  # 指数退避
                    continue
                
                return response
            
            except RequestException as e:
                logger.error(f"请求异常: {url}, 错误: {str(e)}")
                if i < retry_times:
                    logger.warning(f"准备第 {i+1} 次重试: {url}")
                    time.sleep(settings.DOWNLOAD_DELAY * (i + 1))  # 指数退避
                else:
                    logger.error(f"达到最大重试次数，放弃请求: {url}")
                    return None
        
        return None
    
    @abstractmethod
    def parse(self, response: requests.Response) -> List[Dict[str, Any]]:
        """
        解析响应并提取热搜数据
        
        Args:
            response: HTTP响应对象
            
        Returns:
            解析后的热搜数据列表，每个热搜项为一个字典
        """
        pass
    
    def normalize_data(self, items: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        标准化热搜数据，确保数据格式一致
        
        Args:
            items: 原始热搜数据列表
            
        Returns:
            标准化后的热搜数据列表
        """
        normalized_items = []
        
        for item in items:
            # 确保必要字段存在
            normalized_item = {
                "title": item.get("title", ""),  # 热搜标题
                "url": item.get("url", ""),  # 热搜链接
                "platform": self.platform,  # 平台标识
                "rank": item.get("rank", 0),  # 排名
                "hot_value": item.get("hot_value", 0),  # 热度值
                "hot_value_format": item.get("hot_value_format", ""),  # 格式化的热度值
                "category": item.get("category", ""),  # 分类
                "tag": item.get("tag", ""),  # 标签
                "description": item.get("description", ""),  # 描述
                "crawl_time": datetime.now().isoformat(),  # 抓取时间
            }
            
            # 添加其他可能的字段
            for key, value in item.items():
                if key not in normalized_item:
                    normalized_item[key] = value
            
            normalized_items.append(normalized_item)
        
        return normalized_items
    
    def run(self) -> List[Dict[str, Any]]:
        """
        运行爬虫，抓取并解析数据
        
        Returns:
            处理后的热搜数据列表
        """
        if not self.enabled:
            logger.info(f"爬虫 {self.name} 已禁用，跳过运行")
            return []
        
        if not self.start_urls:
            logger.error(f"爬虫 {self.name} 没有设置起始URL")
            return []
        
        all_items = []
        
        for url in self.start_urls:
            logger.info(f"爬虫 {self.name} 开始抓取: {url}")
            
            response = self.make_request(url)
            if not response:
                logger.error(f"爬虫 {self.name} 请求失败: {url}")
                continue
            
            try:
                items = self.parse(response)
                normalized_items = self.normalize_data(items)
                all_items.extend(normalized_items)
                
                logger.info(f"爬虫 {self.name} 成功抓取 {len(normalized_items)} 条数据")
            except Exception as e:
                logger.exception(f"爬虫 {self.name} 解析数据异常: {str(e)}")
        
        return all_items