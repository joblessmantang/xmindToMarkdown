"""XMind 文件解析模块"""

import os
import zipfile
import json
import base64
import uuid
from typing import Any, Dict, List, Optional


class XMindNode:
    """XMind 思维导图节点"""

    def __init__(self, node_id: str, title: str = "", content: str = ""):
        self.id = node_id
        self.title = title
        self.content = content
        self.children: List["XMindNode"] = []
        self.images: List[Dict[str, Any]] = []
        self.attributes: Dict[str, Any] = {}
        self.level = 0
        self.position = 0

    def add_child(self, child: "XMindNode") -> None:
        child.level = self.level + 1
        self.children.append(child)

    def add_image(self, image_id: str, image_data: bytes, image_type: str = "png") -> None:
        self.images.append({
            "id": image_id,
            "data": image_data,
            "type": image_type,
        })

    def __repr__(self) -> str:
        return f"XMindNode(title={self.title}, children={len(self.children)}, images={len(self.images)})"


class XMindParser:
    """XMind 文件解析器 - 支持 XMind 8 和 XMind Zen"""

    def __init__(self):
        self.content_data: Optional[List[Dict]] = None
        self.images: Dict[str, bytes] = {}
        self.root_node: Optional[XMindNode] = None
        self.title: str = ""

    def parse_file(self, xmind_path: str) -> XMindNode:
        """解析 XMind 文件"""
        if not os.path.exists(xmind_path):
            raise FileNotFoundError(f"文件不存在: {xmind_path}")

        with zipfile.ZipFile(xmind_path, "r") as zf:
            self._extract_contents(zf)
            self._extract_images(zf)
            self.root_node = self._parse_content()
            return self.root_node

    def _extract_contents(self, zf: zipfile.ZipFile) -> None:
        """提取内容"""
        for name in zf.namelist():
            if name == "content.json":
                content = zf.read(name)
                self.content_data = json.loads(content)
            elif name == "content.xml":
                pass  # XML 格式暂不支持

    def _extract_images(self, zf: zipfile.ZipFile) -> None:
        """提取图片资源"""
        for name in zf.namelist():
            if name.startswith("resources/") and not name.endswith("/"):
                try:
                    self.images[name] = zf.read(name)
                except Exception:
                    pass

    def _parse_content(self) -> XMindNode:
        """解析内容"""
        if not self.content_data:
            return XMindNode("root", "Empty Map")

        for sheet in self.content_data:
            if sheet.get("class") == "sheet":
                root_topic = sheet.get("rootTopic")
                if root_topic:
                    self.title = self._extract_title(root_topic)
                    return self._parse_topic(root_topic)

        return XMindNode("root", self.title or "Untitled")

    def _extract_title(self, topic: Dict) -> str:
        """提取标题"""
        if "title" in topic and topic["title"]:
            return topic["title"]
        if "attributedTitle" in topic:
            for attr in topic["attributedTitle"]:
                if "text" in attr:
                    return attr["text"]
        return "Untitled"

    def _parse_topic(self, topic: Dict, level: int = 0) -> XMindNode:
        """解析主题节点"""
        node_id = topic.get("id", self._generate_id())
        title = self._extract_title(topic)
        content = title

        node = XMindNode(node_id, title, content)
        node.level = level

        if "image" in topic:
            img_info = topic["image"]
            if isinstance(img_info, dict):
                src = img_info.get("src", "")
                if src:
                    image_id = self._generate_id()
                    img_data = self._get_image_data(src)
                    if img_data:
                        img_type = self._get_image_type(src)
                        node.add_image(image_id, img_data, img_type)

        children_data = topic.get("children", {})
        if isinstance(children_data, dict):
            attached = children_data.get("attached", [])
            for child_data in attached:
                if isinstance(child_data, dict):
                    child_node = self._parse_topic(child_data, level + 1)
                    node.add_child(child_node)
        elif isinstance(children_data, list):
            for child_data in children_data:
                if isinstance(child_data, dict):
                    child_node = self._parse_topic(child_data, level + 1)
                    node.add_child(child_node)

        return node

    def _get_image_data(self, src: str) -> Optional[bytes]:
        """获取图片数据"""
        src = src.replace("xap:", "")

        if src in self.images:
            return self.images[src]

        for name, data in self.images.items():
            if name.endswith(os.path.basename(src)):
                return data

        return None

    def _get_image_type(self, path: str) -> str:
        """获取图片类型"""
        ext = os.path.splitext(path)[1].lower()
        type_map = {
            ".png": "png",
            ".jpg": "jpg",
            ".jpeg": "jpeg",
            ".gif": "gif",
            ".svg": "svg",
            ".webp": "webp",
        }
        return type_map.get(ext, "png")

    def _generate_id(self) -> str:
        """生成唯一 ID"""
        return str(uuid.uuid4())[:8]

    def get_all_images(self) -> Dict[str, bytes]:
        """获取所有图片"""
        return self.images.copy()

    def get_title(self) -> str:
        """获取标题"""
        return self.title or "Untitled"
