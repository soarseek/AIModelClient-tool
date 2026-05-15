# AI Model Client

基于 Python 和 Qt 的跨平台桌面应用程序，用于调用大语言模型。

## 功能特性

- 支持多种 AI 协议（OpenAI、Azure OpenAI 等）
- 自定义模型 URL、API Key 和模型 ID
- 简洁的对话界面
- 跨平台支持（Windows、macOS、Linux）

## 界面预览

![应用界面](docs/images/home.png)

## 技术栈

- Python 3.8+
- PyQt6
- requests

## 安装与运行

```bash
pip install -r requirements.txt
python main.py
```

## 项目结构

```
ai-model-client/
├── main.py              # 程序入口
├── config/              # 配置模块
│   └── settings.py     # 配置管理
├── core/                # 核心业务逻辑
│   ├── api_client.py   # API客户端
│   ├── exceptions.py   # 自定义异常
│   └── protocol.py     # 协议处理
└── ui/                  # UI界面模块
    ├── main_window.py  # 主窗口
    ├── widgets.py      # UI组件
    └── styles.py       # 样式配置
```

## 使用说明

1. 在设置区域输入 API 信息
2. 在底部输入框输入问题
3. 点击发送或按 Enter 发送消息