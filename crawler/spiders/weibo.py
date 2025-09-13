# 微博热搜爬虫
import json
import re
from typing import Dict, List, Any

import requests
from bs4 import BeautifulSoup

from crawler.spiders.base import BaseSpider

class WeiboSpider(BaseSpider):
    """
    微博热搜爬虫
    抓取微博热搜榜单数据
    """
    name = "weibo_spider"
    platform = "weibo"
    description = "微博热搜榜爬虫"
    start_urls = ["https://s.weibo.com/top/summary"]
    
    def parse(self, response: requests.Response) -> List[Dict[str, Any]]:
        """
        解析微博热搜页面
        
        Args:
            response: HTTP响应对象
            
        Returns:
            解析后的热搜数据列表
        """
        items = []
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # 查找热搜列表
        hot_list = soup.select('tbody tr')
        
        for index, tr in enumerate(hot_list):
            try:
                # 排名
                rank_elem = tr.select_one('.td-01')
                rank = int(rank_elem.text.strip()) if rank_elem and rank_elem.text.strip().isdigit() else index + 1
                
                # 标题和链接
                title_elem = tr.select_one('.td-02 a')
                if not title_elem:
                    continue
                    
                title = title_elem.text.strip()
                url = "https://s.weibo.com" + title_elem.get('href', '')
                
                # 热度
                hot_value_elem = tr.select_one('.td-02 span')
                hot_value_format = hot_value_elem.text.strip() if hot_value_elem else ""
                hot_value = self._extract_number(hot_value_format)
                
                # 标签
                tag_elem = tr.select_one('.td-03 i')
                tag = tag_elem.text.strip() if tag_elem else ""
                
                items.append({
                    "title": title,
                    "url": url,
                    "rank": rank,
                    "hot_value": hot_value,
                    "hot_value_format": hot_value_format,
                    "tag": tag,
                })
            except Exception as e:
                self.logger.error(f"解析微博热搜项异常: {str(e)}")
        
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