# 热搜聚合门户网站 (NuoMi)

## 项目概述

### 核心定位
一款聚焦**多平台热搜聚合**的轻量级门户网站，通过采集各大热门网站（GitHub、掘金、V2EX、知乎、微博等）的实时热搜数据，为用户提供一站式的热门话题浏览体验，无需注册登录即可快速了解全网热点。

### 项目价值
- **信息价值**: 一站式获取全网热搜，节省用户浏览多个网站的时间
- **技术价值**: 全栈开发实践，涵盖数据爬取、API设计、前端展示
- **学习价值**: 了解各平台热点趋势，把握技术和社会动向
- **展示价值**: 完整的项目作品，体现全栈开发能力

## 技术架构

### 整体架构图
```
┌─────────────────────────────────────────────────────────────┐
│                     前端展示层 (Vue 3)                     │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐          │
│  │  热搜列表   │ │  平台切换   │ │  搜索过滤   │          │
│  └─────────────┘ └─────────────┘ └─────────────┘          │
├─────────────────────────────────────────────────────────────┤
│                    API 接口层 (Python)                     │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐          │
│  │  热搜API    │ │  平台API    │ │  统计API    │          │
│  └─────────────┘ └─────────────┘ └─────────────┘          │
├─────────────────────────────────────────────────────────────┤
│                   数据采集层 (Python)                      │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐          │
│  │  GitHub爬虫 │ │  掘金爬虫   │ │  V2EX爬虫   │          │
│  └─────────────┘ └─────────────┘ └─────────────┘          │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐          │
│  │  知乎爬虫   │ │  微博爬虫   │ │  定时调度   │          │
│  └─────────────┘ └─────────────┘ └─────────────┘          │
├─────────────────────────────────────────────────────────────┤
│                    数据存储层                               │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐          │
│  │ PostgreSQL  │ │    Redis    │ │  日志文件   │          │
│  │  (热搜数据) │ │   (缓存)    │ │   (系统)    │          │
│  └─────────────┘ └─────────────┘ └─────────────┘          │
└─────────────────────────────────────────────────────────────┘
```

### 技术栈选型

#### 前端技术栈
- **框架**: Vue 3 + TypeScript
- **构建工具**: Vite
- **UI组件库**: Element Plus
- **状态管理**: Pinia
- **路由**: Vue Router
- **HTTP客户端**: Axios
- **样式**: SCSS + Tailwind CSS
- **图标**: Element Plus Icons

#### 后端技术栈
- **框架**: FastAPI (Python 3.9+)
- **数据库**: PostgreSQL 14+
- **缓存**: Redis 6+
- **ORM**: SQLAlchemy
- **任务调度**: APScheduler
- **数据采集**: Requests + BeautifulSoup4
- **API文档**: Swagger/OpenAPI

#### 数据采集技术栈
- **HTTP库**: Requests + httpx
- **解析库**: BeautifulSoup4 + lxml
- **反爬虫**: 请求头轮换 + 延时控制
- **数据清洗**: 正则表达式 + 字符串处理
- **定时任务**: APScheduler

#### 部署运维
- **容器化**: Docker + Docker Compose
- **Web服务器**: Nginx
- **进程管理**: Supervisor
- **监控**: 简单日志监控
- **CI/CD**: GitHub Actions

## 核心功能模块

### 1. 热搜展示模块
- **多平台聚合**: 展示GitHub、掘金、V2EX、知乎、微博等平台热搜
- **实时更新**: 定时刷新热搜数据，保持内容时效性
- **分类展示**: 按平台、时间、热度等维度分类展示
- **响应式设计**: 支持PC端和移动端访问
- **搜索过滤**: 支持关键词搜索和内容过滤

### 2. 数据采集模块
- **多平台爬虫**: 针对不同平台的专用爬虫
- **定时采集**: 自动定时抓取最新热搜数据
- **反爬虫策略**: 请求头轮换、延时控制、IP代理
- **数据清洗**: 标题格式化、重复数据过滤
- **异常处理**: 完善的错误处理和重试机制

### 3. API服务模块
- **热搜API**: 提供各平台热搜数据接口
- **平台API**: 获取支持的平台列表
- **统计API**: 热搜数据统计和分析
- **缓存优化**: Redis缓存提高响应速度
- **接口文档**: 自动生成API文档

### 4. 数据存储模块
- **热搜数据存储**: PostgreSQL存储结构化热搜数据
- **缓存机制**: Redis缓存热点数据
- **数据去重**: 避免重复热搜条目
- **历史数据**: 保留热搜历史趋势
- **数据清理**: 定期清理过期数据

### 5. 系统监控模块
- **采集监控**: 监控各平台数据采集状态
- **性能监控**: API响应时间和系统负载
- **错误日志**: 记录和分析系统错误
- **数据统计**: 热搜数据量和更新频率统计
- **健康检查**: 系统组件健康状态检查

## 项目结构

```
nuomi/
├── frontend/                 # 前端项目 (Vue3)
│   ├── src/
│   │   ├── components/       # 组件
│   │   │   ├── HotList.vue   # 热搜列表组件
│   │   │   ├── PlatformTabs.vue # 平台切换组件
│   │   │   └── SearchBox.vue # 搜索框组件
│   │   ├── views/           # 页面
│   │   │   └── Home.vue     # 主页
│   │   ├── stores/          # 状态管理
│   │   │   └── hotSearch.ts # 热搜数据状态
│   │   ├── api/             # API接口
│   │   │   └── hotSearch.ts # 热搜API
│   │   ├── utils/           # 工具函数
│   │   └── assets/          # 静态资源
│   ├── public/              # 公共文件
│   ├── package.json
│   └── vite.config.ts
├── backend/                  # 后端项目 (FastAPI)
│   ├── app/
│   │   ├── api/             # API路由
│   │   │   ├── hot_search.py # 热搜接口
│   │   │   └── platforms.py  # 平台接口
│   │   ├── core/            # 核心配置
│   │   │   ├── config.py    # 配置文件
│   │   │   └── database.py  # 数据库配置
│   │   ├── models/          # 数据模型
│   │   │   └── hot_search.py # 热搜数据模型
│   │   ├── services/        # 业务逻辑
│   │   │   └── hot_search_service.py
│   │   ├── utils/           # 工具函数
│   │   └── main.py          # 应用入口
│   ├── requirements.txt
│   └── Dockerfile
├── crawler/                  # 数据采集 (Python)
│   ├── spiders/             # 爬虫模块
│   │   ├── github_spider.py # GitHub热搜爬虫
│   │   ├── juejin_spider.py # 掘金热搜爬虫
│   │   ├── v2ex_spider.py   # V2EX热搜爬虫
│   │   ├── zhihu_spider.py  # 知乎热搜爬虫
│   │   └── weibo_spider.py  # 微博热搜爬虫
│   ├── scheduler/           # 任务调度
│   │   └── task_scheduler.py
│   ├── utils/               # 工具函数
│   │   ├── http_client.py   # HTTP客户端
│   │   └── data_cleaner.py  # 数据清洗
│   ├── config/              # 配置文件
│   │   └── settings.py
│   └── requirements.txt
├── deployment/               # 部署配置
│   ├── docker-compose.yml
│   ├── nginx.conf
│   └── supervisord.conf
├── docs/                     # 文档
│   ├── api.md               # API文档
│   └── deployment.md        # 部署文档
├── tests/                    # 测试
└── README.md
```

## 开发计划

### 第一阶段：基础架构搭建
- [x] 项目初始化和环境配置
- [x] 数据库设计和初始化（热搜数据表）
- [x] 后端API框架搭建（FastAPI）
- [x] 前端项目初始化（Vue3 + Vite）
- [ ] 基础的CI/CD流程

### 第二阶段：数据采集开发
- [x] GitHub热搜爬虫开发
- [x] 掘金热搜爬虫开发
- [x] V2EX热搜爬虫开发
- [x] 知乎热搜爬虫开发
- [x] 微博热搜爬虫开发
- [x] 定时任务调度系统

### 第三阶段：API和前端开发
- [x] 热搜数据API接口
- [x] 平台管理API接口
- [x] 前端热搜列表组件
- [x] 平台切换功能
- [x] 搜索和过滤功能
- [x] 响应式设计优化

### 第四阶段：部署和优化
- [x] 生产环境部署
- [ ] 数据缓存优化
- [ ] 接口性能优化
- [ ] 监控和日志系统
- [ ] 文档完善

## 快速开始

### 环境要求
- Python 3.9+
- Node.js 16+
- PostgreSQL 14+
- Redis 6+
- Docker (可选)

### 本地开发
```bash
# 1. 克隆项目
git clone <repository-url>
cd nuomi

# 2. 启动数据库服务
docker-compose up -d postgres redis

# 3. 启动后端服务
cd backend-api
pip install -r requirements.txt
uvicorn main:app --reload

# 4. 启动前端服务
cd frontend-web
npm install
npm run dev

# 5. 启动数据采集服务
cd data-collector
python scheduler.py
```

## 贡献指南

1. Fork 项目
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 打开 Pull Request

## 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情。

## 联系方式

- 项目维护者: [Your Name]
- 邮箱: [your.email@example.com]
- 项目链接: [https://github.com/yourusername/nuomi](https://github.com/yourusername/nuomi)

---

**注意**: 本项目仅用于学习和技术研究目的，请遵守相关网站的robots.txt协议和使用条款。#   n u o m i - r s s  
 