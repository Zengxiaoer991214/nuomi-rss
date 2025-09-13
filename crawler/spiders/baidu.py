# 百度热搜爬虫
import json
import re
from typing import Dict, List, Any

import requests
from bs4 import BeautifulSoup

from crawler.spiders.base import BaseSpider

class BaiduSpider(BaseSpider):
    """
    百度热搜爬虫
    抓取百度热搜榜单数据
    """
    name = "baidu_spider"
    platform = "baidu"
    description = "百度热搜榜爬虫"
    start_urls = ["https://top.baidu.com/board?tab=realtime"]
    
    def parse(self, response: requests.Response) -> List[Dict[str, Any]]:
        """
        解析百度热搜页面
        
        Args:
            response: HTTP响应对象
            
        Returns:
            解析后的热搜数据列表
        """
        items = []
        
        try:
            # 百度热搜页面使用JavaScript渲染，尝试从HTML中提取初始数据
            # 查找包含热搜数据的JSON
            data_pattern = re.search(r'<!--s-data:(.*?)-->\s*</script>', response.text)
            if not data_pattern:
                return items
                
            json_data = json.loads(data_pattern.group(1))
            content = json_data.get('data', {}).get('cards', [])
            
            if not content or len(content) == 0:
                return items
                
            # 获取热搜列表
            hot_list = content[0].get('content', [])
            
            for index, item in enumerate(hot_list):
                try:
                    # 排名
                    rank = index + 1
                    
                    # 标题和链接
                    title = item.get('query', '')
                    url = item.get('url', '')
                    if not title or not url:
                        continue
                    
                    # 热度
                    hot_value_format = item.get('hotScore', '')
                    hot_value = int(hot_value_format) if hot_value_format and str(hot_value_format).isdigit() else 0
                    
                    # 描述
                    description = item.get('desc', '')
                    
                    # 图片
                    img_url = item.get('img', '')
                    
                    # 标签
                    tag = item.get('hotTag', '')
                    
                    items.append({
                        "title": title,
                        "url": url,
                        "rank": rank,
                        "hot_value": hot_value,
                        "hot_value_format": str(hot_value_format),
                        "tag": tag,
                        "description": description,
                        "img_url": img_url,
                    })
                except Exception as e:
                    self.logger.error(f"解析百度热搜项异常: {str(e)}")
        except Exception as e:
            self.logger.error(f"解析百度热搜页面异常: {str(e)}")
        
        return items