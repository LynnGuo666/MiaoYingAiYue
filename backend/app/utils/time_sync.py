import time
import socket
import struct
from datetime import datetime, timezone, timedelta
from typing import Optional, Tuple
import asyncio
import ntplib
from app.config import settings

class TimeSyncService:
    def __init__(self):
        self.ntp_client = ntplib.NTPClient()
        self.last_sync_time = 0
        self.time_offset = 0
        self.sync_interval = settings.time_sync_interval

    async def sync_with_ntp(self) -> Optional[float]:
        """同步NTP时间并返回时间偏移"""
        try:
            response = self.ntp_client.request(settings.ntp_server, timeout=5)
            ntp_time = response.tx_time
            local_time = time.time()
            self.time_offset = ntp_time - local_time
            self.last_sync_time = local_time
            return self.time_offset
        except Exception as e:
            print(f"NTP sync failed: {e}")
            return None

    def get_server_time(self) -> float:
        """获取服务器校准时间"""
        current_time = time.time()
        return current_time + self.time_offset

    def get_server_time_ms(self) -> int:
        """获取服务器校准时间（毫秒）"""
        return int(self.get_server_time() * 1000)

    def get_china_time(self) -> datetime:
        """获取中国标准时间"""
        utc_time = datetime.fromtimestamp(self.get_server_time(), timezone.utc)
        china_time = utc_time.astimezone(timezone(timedelta(hours=8)))
        return china_time

    async def ensure_synced(self):
        """确保时间已同步"""
        if time.time() - self.last_sync_time > self.sync_interval:
            await self.sync_with_ntp()

    def get_performance_time(self) -> dict:
        """获取演奏时间信息"""
        server_time = self.get_server_time()
        china_time = self.get_china_time()
        return {
            "timestamp_ms": self.get_server_time_ms(),
            "iso_time": china_time.isoformat(),
            "chinese_time": china_time.strftime("%Y年%m月%d日 %H:%M:%S.%f")[:-3],
            "offset_ms": int(self.time_offset * 1000)
        }

# 全局时间同步服务实例
time_sync_service = TimeSyncService()