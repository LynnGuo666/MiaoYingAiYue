# 喵嘤爱乐乐团 - Minecraft音乐演奏同步系统

一个专为Minecraft社区服设计的音乐演奏同步系统，支持高精度时间同步、MIDI文件管理和乐团协作。

## 🎯 项目特性

### 🎵 核心功能
- **高精度时间同步**: 中国标准时间，误差小于20毫秒
- **MIDI文件支持**: 完整的MIDI解析和多音轨分离
- **实时演奏同步**: WebSocket实时通信，支持多人协作
- **用户权限管理**: 支持管理员、指挥、演奏员等角色

### 🏗️ 技术架构
- **后端**: Python FastAPI + SQLite/PostgreSQL + Redis(可选)
- **前端**: Next.js 14 + TypeScript + Tailwind CSS
- **实时通信**: WebSocket + 高精度时间同步
- **部署**: Docker + Nginx

### ⛏️ Minecraft集成
- **Forge模组支持**: 1.20.1版本模组开发框架
- **游戏内演奏**: Minecraft内实时音乐播放
- **网络同步**: 与后端系统完美集成

## 🚀 快速开始

### 环境要求
- Docker & Docker Compose (可选)
- Node.js 18+ (开发环境)
- Python 3.11+ (开发环境)

### 一键部署

#### 使用SQLite（推荐，简单部署）
```bash
# 克隆项目
git clone <repository-url>
cd MiaoYingAiYue

# 使用简化版Docker Compose
docker-compose -f docker-compose.simple.yml up -d

# 查看服务状态
docker-compose -f docker-compose.simple.yml ps
```

#### 使用PostgreSQL（生产环境）
```bash
# 克隆项目
git clone <repository-url>
cd MiaoYingAiYue

# 启动所有服务
docker-compose up -d

# 查看服务状态
docker-compose ps
```

### 开发环境

#### 快速启动（推荐）
```bash
# 一键启动开发环境
./start-dev.sh
```

#### 手动启动

**后端开发**
```bash
cd backend

# 创建虚拟环境
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# 或 venv\\Scripts\\activate  # Windows

# 安装依赖
pip install -r requirements.txt

# 配置环境变量
cp .env.example .env
# 编辑 .env 文件（已默认配置为SQLite）

# 初始化数据库
python init_db.py

# 启动开发服务器
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

**前端开发**
```bash
cd frontend

# 安装依赖
npm install

# 创建环境配置
echo "NEXT_PUBLIC_API_URL=http://localhost:8000" > .env.local

# 启动开发服务器
npm run dev
```

## 📚 使用指南

### 默认账户
- **管理员**: `admin` / `admin123`

### 基本使用流程

1. **注册/登录**: 访问系统并创建账户
2. **上传乐谱**: 支持MIDI和PDF格式
3. **创建演奏会话**: 设置时间、速度等参数
4. **加入演奏**: 选择乐器并参与协作
5. **开始演奏**: 享受高精度同步的音乐体验

### API文档
- 后端API文档: `http://localhost:8000/docs`
- 前端界面: `http://localhost:3000`

## 🔧 配置说明

### 环境变量

#### 后端 (.env)
```env
# 数据库 (SQLite - 默认)
DATABASE_URL=sqlite:///./miaoying_music.db

# 或 PostgreSQL (生产环境)
# DATABASE_URL=postgresql://user:password@localhost/miaoying_music

# Redis (可选)
REDIS_URL=redis://localhost:6379

# JWT
SECRET_KEY=your-secret-key-here
ACCESS_TOKEN_EXPIRE_MINUTES=30

# 文件上传
UPLOAD_DIR=./uploads
MAX_FILE_SIZE=10485760
```

#### 前端 (.env.local)
```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

## 🗂️ 项目结构

```
MiaoYingAiYue/
├── backend/                 # FastAPI 后端
│   ├── app/
│   │   ├── models/         # 数据库模型
│   │   ├── schemas/        # Pydantic 模式
│   │   ├── routers/        # API 路由
│   │   ├── services/       # 业务逻辑
│   │   └── utils/          # 工具函数
│   ├── uploads/            # 文件上传目录
│   └── requirements.txt    # Python 依赖
├── frontend/               # Next.js 前端
│   ├── src/
│   │   ├── app/           # 应用页面
│   │   ├── components/    # React 组件
│   │   ├── lib/           # 工具函数
│   │   └── types/         # TypeScript 类型
│   └── package.json       # Node.js 依赖
├── forge-mod/             # Minecraft Forge 模组
│   └── src/main/java/     # Java 源码
├── docker-compose.yml     # Docker 编排
├── nginx.conf            # Nginx 配置
└── README.md             # 项目说明
```

## 🎨 界面预览

### 主要页面
- **首页**: 系统概览和快速操作
- **乐谱库**: MIDI文件管理和预览
- **演奏厅**: 实时同步演奏界面
- **用户中心**: 个人信息管理

### 功能特色
- 响应式设计，支持移动端
- 深色模式支持
- 实时时间同步显示
- 拖拽上传MIDI文件
- WebSocket实时状态更新

## 🔒 安全特性

- JWT Token 认证
- 密码加密存储
- 文件上传安全验证
- CORS 跨域保护
- API 访问权限控制

## 🚦 性能优化

- 数据库索引优化
- Redis 缓存层
- 静态资源CDN
- Gzip 压缩
- 数据库连接池

## 🤝 贡献指南

1. Fork 本项目
2. 创建功能分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 创建 Pull Request

## 📄 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情。

## 🙏 致谢

- FastAPI - 现代化的 Python Web 框架
- Next.js - React 全栈框架
- PostgreSQL - 强大的开源数据库
- Docker - 容器化部署平台
- Minecraft - 无限可能的沙盒游戏

## 📞 联系我们

- 项目主页: [GitHub Repository]
- 问题反馈: [GitHub Issues]
- 讨论社区: [GitHub Discussions]

---

**喵嘤爱乐乐团** - 让音乐在Minecraft世界中完美融合！ 🎵⛏️