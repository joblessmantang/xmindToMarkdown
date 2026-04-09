# XMind to Markdown Converter

将 XMind 文件转换为 Markdown 格式，支持图片提取和批量上传。

## 功能特性

- 解析 XMind 文件（支持 .xmind 格式）
- 提取并处理思维导图中的图片
- 支持图片上传到图床（支持 Sm.ms、Imgur 等）
- 批量转换多个文件
- 自定义 Markdown 输出格式

## 安装

```bash
pip install -r requirements.txt
```

## 配置

编辑 `config.json` 文件：

```json
{
  "image_upload": {
    "enabled": true,
    "provider": "smms",  // 可选: smms, imgur
    "smms_token": "your_smms_token",
    "imgur_client_id": "your_imgur_client_id"
  },
  "output": {
    "format": "standard",  // standard, obsidian, notion
    "include_images": true,
    "image_prefix": "images/"
  },
  "batch": {
    "input_folder": "./input",
    "output_folder": "./output"
  }
}
```

## 使用方法

### 单文件转换

```python
from src.batch_converter import BatchConverter

converter = BatchConverter()
converter.convert_file("input/example.xmind", "output/example.md")
```

### 批量转换

```python
converter = BatchConverter()
converter.batch_convert()
```

### 命令行使用

```bash
python -m src.batch_converter --input ./input --output ./output
```

## 项目结构

```
xmindToMarkdown/
├── config.json           # 配置文件
├── requirements.txt      # 依赖列表
├── README.md            # 说明文档
└── src/
    ├── __init__.py
    ├── config.py         # 配置管理
    ├── xmind_parser.py   # XMind 解析器
    ├── markdown_generator.py  # Markdown 生成器
    ├── image_handler.py  # 图片处理和上传
    └── batch_converter.py # 批量转换主程序
```

## 支持的 XMind 版本

- XMind 8
- XMind Zen

## 图片上传服务

### Sm.ms
1. 访问 https://sm.ms 注册账号
2. 在 API 页面获取 Token
3. 填入配置文件

### Imgur
1. 访问 https://api.imgur.com/oauth2/addclient 注册应用
2. 获取 Client ID
3. 填入配置文件

## License

MIT
