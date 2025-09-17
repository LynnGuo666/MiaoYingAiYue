from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from typing import List
import asyncio
import json
from app.utils import time_sync_service

router = APIRouter(prefix="/time", tags=["time synchronization"])

class ConnectionManager:
    def __init__(self):
        self.active_connections: List[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)

    def disconnect(self, websocket: WebSocket):
        self.active_connections.remove(websocket)

    async def send_time_update(self, time_data: dict):
        for connection in self.active_connections:
            try:
                await connection.send_text(json.dumps(time_data))
            except:
                # 连接可能已断开，移除它
                self.active_connections.remove(connection)

manager = ConnectionManager()

@router.get("/server")
async def get_server_time():
    """获取服务器时间"""
    await time_sync_service.ensure_synced()
    return time_sync_service.get_performance_time()

@router.get("/sync")
async def sync_time():
    """强制同步NTP时间"""
    offset = await time_sync_service.sync_with_ntp()
    if offset is not None:
        return {
            "status": "success",
            "offset_ms": int(offset * 1000),
            "server_time": time_sync_service.get_performance_time()
        }
    else:
        return {
            "status": "error",
            "message": "Failed to sync with NTP server"
        }

@router.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await manager.connect(websocket)
    try:
        while True:
            # 每100ms发送一次时间更新
            time_data = time_sync_service.get_performance_time()
            await manager.send_time_update(time_data)
            await asyncio.sleep(0.1)
    except WebSocketDisconnect:
        manager.disconnect(websocket)