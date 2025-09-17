from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from app.config import settings
from app.database import engine
from app.models import Base
from app.routers import (
    users_router, sheet_music_router, performance_router,
    time_sync_router, files_router
)
from app.utils import time_sync_service
import uvicorn
import asyncio

# 创建数据库表
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="喵嘤爱乐乐团 API",
    description="Minecraft社区服音乐演奏同步系统",
    version="1.0.0"
)

# 配置CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 静态文件服务
app.mount("/static", StaticFiles(directory="static"), name="static")

# 包含路由
app.include_router(users_router)
app.include_router(sheet_music_router)
app.include_router(performance_router)
app.include_router(time_sync_router)
app.include_router(files_router)

@app.on_event("startup")
async def startup_event():
    """应用启动时的初始化"""
    # 创建上传目录
    import os
    os.makedirs(os.path.join(settings.upload_dir, "midi"), exist_ok=True)
    os.makedirs(os.path.join(settings.upload_dir, "pdf"), exist_ok=True)

    # 启动时同步时间
    await time_sync_service.sync_with_ntp()

    # 启动时间同步后台任务
    asyncio.create_task(time_sync_task())

@app.on_event("shutdown")
async def shutdown_event():
    """应用关闭时的清理"""
    pass

async def time_sync_task():
    """后台时间同步任务"""
    while True:
        try:
            await asyncio.sleep(settings.time_sync_interval)
            await time_sync_service.sync_with_ntp()
        except Exception as e:
            print(f"Time sync error: {e}")

@app.get("/")
async def root():
    """根路径"""
    return {
        "message": "欢迎使用喵嘤爱乐乐团 API",
        "version": "1.0.0",
        "docs": "/docs"
    }

@app.get("/health")
async def health_check():
    """健康检查"""
    return {
        "status": "healthy",
        "timestamp": time_sync_service.get_performance_time()
    }

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )