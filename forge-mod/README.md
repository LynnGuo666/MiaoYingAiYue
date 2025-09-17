# 喵嘤爱乐乐团 Minecraft Forge 模组

## 📋 模组信息
- **版本**: 1.20.1
- **Minecraft**: 1.20.1
- **Forge**: 47.2.0+

## 🎯 功能特性

### 游戏内集成
- **演奏控制面板**: 游戏内UI界面
- **实时拍子显示**: 视觉化拍子指示器
- **乐器选择界面**: 支持多种乐器类型

### 网络同步
- **WebSocket连接**: 与后端实时通信
- **高精度时间同步**: 误差小于20毫秒
- **延迟补偿**: 自动网络延迟校准

### 音乐播放
- **MIDI播放**: 游戏内MIDI文件播放
- **多音轨支持**: 同时播放多个音轨
- **音效控制**: 音量和音调调节

### 社交功能
- **乐团成员列表**: 显示在线成员
- **实时语音聊天**: 与演奏系统集成
- **状态指示器**: 显示演奏状态

## 🔧 开发环境

### 环境要求
- JDK 17+
- Minecraft 1.20.1
- Forge MDK 47.2.0+
- IntelliJ IDEA (推荐)

### 构建和测试
```bash
# 克隆MDK
git clone https://github.com/MinecraftForge/MinecraftForge.git -b 1.20.1

# 设置开发环境
./gradlew setupDecompWorkspace

# 构建模组
./gradlew build

# 运行测试环境
./gradlew runClient
```

## 🗂️ 模组结构

```
MiaoYingMusicMod/
├── src/main/java/com/miaoying/music/
│   ├── MiaoYingMusicMod.java         # 主模组类
│   ├── config/
│   │   ├── ModConfig.java            # 配置管理
│   │   └── ClientConfig.java         # 客户端配置
│   ├── network/
│   │   ├── NetworkHandler.java       # 网络通信
│   │   ├── packets/
│   │   │   ├── TimeSyncPacket.java   # 时间同步包
│   │   │   ├── MusicControlPacket.java # 音乐控制包
│   │   │   └── SessionStatusPacket.java # 会话状态包
│   ├── ui/
│   │   ├── ConductorGUI.java         # 指挥界面
│   │   ├── PerformanceHUD.java       # 演奏HUD
│   │   └── InstrumentSelectGUI.java   # 乐器选择界面
│   ├── audio/
│   │   ├── MidiPlayer.java            # MIDI播放器
│   │   ├── InstrumentSound.java      # 乐器音效
│   │   └── SoundManager.java         # 音效管理
│   ├── time/
│   │   ├── TimeSyncManager.java      # 时间同步管理
│   │   └── NtpClient.java            # NTP客户端
│   ├── session/
│   │   ├── SessionManager.java       # 会话管理
│   │   ├── PerformanceSession.java   # 演奏会话
│   │   └── Participant.java          # 参与者管理
│   └── integration/
│       ├── ServerIntegration.java    # 服务器集成
│       └── ApiClient.java            # API客户端
├── src/main/resources/
│   ├── assets/miaoyingmusic/
│   │   ├── lang/                    # 语言文件
│   │   ├── sounds/                  # 音效文件
│   │   ├── textures/                # 纹理文件
│   │   └── models/                  # 模型文件
│   ├── META-INF/mods.toml           # 模组信息
│   └── pack.mcmeta                  # 资源包信息
└── gradle.properties                # 构建配置
```

## 🔌 API 集成

### 后端连接
模组与后端系统通过WebSocket连接，主要API端点：

- `ws://localhost:8000/time/ws` - 时间同步
- `ws://localhost:8000/performance/sessions/{id}/ws` - 演奏会话
- `GET /api/time/server` - 服务器时间
- `POST /api/performance/sessions/{id}/join` - 加入会话

### 数据格式
```json
{
  "type": "time_sync",
  "data": {
    "timestamp_ms": 1634567890123,
    "chinese_time": "2023年10月20日 15:30:45.123",
    "offset_ms": 5
  }
}
```

## 🎮 使用方法

### 安装模组
1. 下载模组JAR文件
2. 放入Minecraft的mods文件夹
3. 启动游戏

### 基本操作
1. **连接服务器**: 在游戏中输入服务器地址
2. **选择乐器**: 打开乐器选择界面
3. **加入会话**: 选择演奏会话加入
4. **开始演奏**: 等待指挥开始信号

### 快捷键
- `M` - 打开主菜单
- `P` - 打开演奏界面
- `I` - 打开乐器选择
- `ESC` - 关闭界面

## 🛠️ 开发计划

### Phase 1: 基础功能
- [x] 模组框架搭建
- [ ] 基本UI界面
- [ ] 网络连接
- [ ] 时间同步

### Phase 2: 音乐功能
- [ ] MIDI播放器
- [ ] 乐器音效
- [ ] 多音轨支持
- [ ] 音效控制

### Phase 3: 高级功能
- [ ] 语音聊天集成
- [ ] 录制功能
- [ ] 效果器支持
- [ ] 自定义乐器

## 🐛 已知问题

- 网络延迟可能影响同步精度
- 部分音效在特定环境中可能异常
- 模组与其他音频模组可能存在冲突

## 🤝 贡献指南

欢迎提交Issue和Pull Request来改进模组功能！

## 📄 许可证

MIT License