# 知乎热榜爬虫
import json
import re
from typing import Dict, List, Any

import requests
from bs4 import BeautifulSoup

from crawler.spiders.base import BaseSpider

class ZhihuSpider(BaseSpider):
    """
    知乎热榜爬虫
    抓取知乎热榜数据
    """
    name = "zhihu_spider"
    platform = "zhihu"
    description = "知乎热榜爬虫"
    start_urls = ["https://www.zhihu.com/hot"]
    
    def __init__(self):
        super().__init__()
        # 知乎需要特殊的请求头
        self.headers.update({
            'x-requested-with': 'fetch',
            'sec-ch-ua': '"Google Chrome";v="113", "Chromium";v="113", "Not-A.Brand";v="24"',
            'sec-ch-ua-mobile': '?0',
            'sec-ch-ua-platform': '"Windows"',
        })
    
    def parse(self, response: requests.Response) -> List[Dict[str, Any]]:
        """
        解析知乎热榜页面
        
        Args:
            response: HTTP响应对象
            
        Returns:
            解析后的热搜数据列表
        """
        items = []
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # 查找热榜列表
        hot_list = soup.select('.HotList-list .HotItem')
        
        for index, item in enumerate(hot_list):
            try:
                # 排名
                rank_elem = item.select_one('.HotItem-index')
                rank = int(rank_elem.text.strip()) if rank_elem and rank_elem.text.strip().isdigit() else index + 1
                
                # 标题和链接
                title_elem = item.select_one('.HotItem-title')
                if not title_elem:
                    continue
                    
                title = title_elem.text.strip()
                
                link_elem = item.select_one('.HotItem-content a')
                url = link_elem.get('href', '') if link_elem else ""
                
                # 热度
                hot_value_elem = item.select_one('.HotItem-metrics')
                hot_value_format = hot_value_elem.text.strip() if hot_value_elem else ""
                hot_value = self._extract_number(hot_value_format)
                
                # 描述
                desc_elem = item.select_one('.HotItem-excerpt')
                description = desc_elem.text.strip() if desc_elem else ""
                
                # 标签
                tag_elem = item.select_one('.HotItem-label')
                tag = tag_elem.text.strip() if tag_elem else ""
                
                items.append({
                    "title": title,
                    "url": url,
                    "rank": rank,
                    "hot_value": hot_value,
                    "hot_value_format": hot_value_format,
                    "tag": tag,
                    "description": description,
                })
            except Exception as e:
                self.logger.error(f"解析知乎热榜项异常: {str(e)}")
        
        return items
    
    def _extract_number(self, text: str) -> int:
        """
        从文本中提取数字
        
        Args:
            text: 包含数字的文本
            
        Returns:
            提取的数字，如果没有找到则返回0
        """
        if not text:
            return 0
            
        # 尝试提取数字
        match = re.search(r'(\d+(?:\.\d+)?)', text)
        if match:
            num_str = match.group(1)
            # 处理单位
            if '万' in text:
                return int(float(num_str) * 10000)
            elif '亿' in text:
                return int(float(num_str) * 100000000)
            else:
                return int(float(num_str))
        return 0