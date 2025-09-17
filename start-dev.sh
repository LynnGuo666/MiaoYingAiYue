#!/bin/bash

# 开发环境启动脚本

echo "🎵 启动喵嘤爱乐乐团开发环境..."

# 检查Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3 未安装，请先安装Python3"
    exit 1
fi

# 检查Node.js
if ! command -v node &> /dev/null; then
    echo "❌ Node.js 未安装，请先安装Node.js"
    exit 1
fi

# 设置后端环境
cd backend

# 创建虚拟环境（如果不存在）
if [ ! -d "venv" ]; then
    echo "🐍 创建Python虚拟环境..."
    python3 -m venv venv
fi

# 激活虚拟环境
echo "🔄 激活虚拟环境..."
source venv/bin/activate

# 安装依赖
echo "📦 安装后端依赖..."
pip install -r requirements.txt

# 创建.env文件
if [ ! -f ".env" ]; then
    echo "⚙️ 创建环境配置文件..."
    cp .env.example .env
    echo "📝 请编辑backend/.env文件配置您的设置"
fi

# 初始化数据库
echo "🗃️ 初始化数据库..."
python init_db.py

# 启动后端
echo "🚀 启动后端服务..."
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000 &
BACKEND_PID=$!

# 等待后端启动
sleep 5

# 设置前端环境
cd ../frontend

# 安装依赖
echo "📦 安装前端依赖..."
npm install

# 创建.env.local文件
if [ ! -f ".env.local" ]; then
    echo "⚙️ 创建前端环境配置文件..."
    echo "NEXT_PUBLIC_API_URL=http://localhost:8000" > .env.local
fi

# 启动前端
echo "🎨 启动前端服务..."
npm run dev &
FRONTEND_PID=$!

echo "✅ 服务启动完成！"
echo "🌐 前端地址: http://localhost:3000"
echo "📚 API文档: http://localhost:8000/docs"
echo "🔑 默认管理员账户: admin / admin123"
echo ""
echo "按 Ctrl+C 停止所有服务"

# 等待中断信号
trap 'echo "🛑 正在停止服务..."; kill $BACKEND_PID $FRONTEND_PID; exit' INT

# 保持脚本运行
wait