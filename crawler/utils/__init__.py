# 工具模块初始化文件

# 导出数据库工具函数，方便直接导入
from crawler.utils.database import (
    init_db,
    get_db,
    get_platform_by_code,
    save_hot_search_items,
    get_latest_hot_searches
)