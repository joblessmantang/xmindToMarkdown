"""Markdown 生成模块"""

import os
import re
from datetime import datetime
from typing import Any, Dict, List, Optional, Tuple

from .xmind_parser import XMindNode


class MarkdownGenerator:
    """Markdown 文档生成器"""

    def __init__(
        self,
        format_type: str = "standard",
        heading_style: str = "atx",
        bullet_marker: str = "-",
        include_timestamps: bool = True,
        include_metadata: bool = True,
    ):
        self.format_type = format_type
        self.heading_style = heading_style
        self.bullet_marker = bullet_marker
        self.include_timestamps = include_timestamps
        self.include_metadata = include_metadata
        self.image_counter = 0
        self.image_replacements: Dict[str, str] = {}

    def generate(self, root_node: XMindNode, title: Optional[str] = None) -> str:
        """生成 Markdown 文档"""
        self.image_counter = 0
        self.image_replacements.clear()

        md_parts: List[str] = []

        if self.include_metadata:
            md_parts.append(self._generate_frontmatter(title or root_node.title))

        md_parts.append(f"# {title or root_node.title}\n")

        if root_node.children:
            for i, child in enumerate(root_node.children):
                md_parts.append(self._generate_node_content(child, is_last= i == len(root_node.children) - 1))
        else:
            md_parts.append(self._generate_node_content(root_node))

        return "\n".join(md_parts)

    def _generate_frontmatter(self, title: str) -> str:
        """生成 YAML frontmatter"""
        if self.format_type == "obsidian":
            tags = self._extract_tags(title)
            return f"""---
title: "{title}"
created: {datetime.now().isoformat()}
tags: {tags}
---

"""
        return f"""---
title: "{title}"
date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
---

"""

    def _extract_tags(self, text: str) -> str:
        """提取标签"""
        tag_pattern = r"#(\w+)"
        tags = re.findall(tag_pattern, text)
        if tags:
            return "[" + ", ".join(f'"{t}"' for t in tags) + "]"
        return "[]"

    def _generate_node_content(self, node: XMindNode, level: int = 0, is_last: bool = False) -> str:
        """生成节点内容"""
        parts: List[str] = []
        indent = "  " * level

        if node.title:
            if level == 0:
                parts.append(f"\n## {node.title}\n")
            else:
                parts.append(f"{indent}{self.bullet_marker} **{node.title}**")

        if node.content and node.content != node.title:
            parts.append(f"{indent}  {node.content}")

        for img in node.images:
            img_markdown = self._generate_image_markdown(img, indent)
            parts.append(img_markdown)

        for child in node.children:
            parts.append(self._generate_node_content(child, level + 1))

        return "\n".join(parts)

    def _generate_image_markdown(self, image: Dict[str, Any], indent: str = "") -> str:
        """生成图片 Markdown"""
        img_id = image.get("id", f"img_{self.image_counter}")
        self.image_counter += 1

        original_src = f"internal://{img_id}"

        self.image_replacements[original_src] = img_id

        return f"{indent}- 📷 图片 [{img_id}]"

    def replace_image_references(self, markdown: str, image_urls: Dict[str, str]) -> str:
        """替换图片引用为实际 URL"""
        result = markdown
        for img_id, url in image_urls.items():
            placeholder = f"📷 图片 [{img_id}]"
            result = result.replace(placeholder, f"\n![{img_id}]({url})\n")
        return result

    def generate_with_images(
        self, root_node: XMindNode, image_urls: Dict[str, str], title: Optional[str] = None
    ) -> str:
        """生成包含图片 URL 的 Markdown"""
        md = self.generate(root_node, title)
        return self.replace_image_references(md, image_urls)

    def generate_toc(self, root_node: XMindNode, max_level: int = 3) -> str:
        """生成目录"""
        toc_lines = ["## 目录\n"]
        self._add_toc_entries(root_node, toc_lines, 1, max_level)
        return "\n".join(toc_lines)

    def _add_toc_entries(
        self, node: XMindNode, lines: List[str], level: int, max_level: int
    ) -> None:
        """添加目录条目"""
        if level <= max_level and node.title:
            indent = "  " * (level - 1)
            anchor = self._create_anchor(node.title)
            lines.append(f"{indent}- [{node.title}](#{anchor})")

        if level < max_level:
            for child in node.children:
                self._add_toc_entries(child, lines, level + 1, max_level)

    def _create_anchor(self, text: str) -> str:
        """创建锚点"""
        anchor = text.lower()
        anchor = re.sub(r"[^\w\s-]", "", anchor)
        anchor = re.sub(r"[-\s]+", "-", anchor)
        return anchor.rstrip("-")

    def generate_structure(self, root_node: XMindNode) -> str:
        """生成纯结构文本"""
        lines: List[str] = []
        self._add_structure_lines(root_node, lines, 0)
        return "\n".join(lines)

    def _add_structure_lines(self, node: XMindNode, lines: List[str], level: int) -> None:
        """添加结构行"""
        indent = "  " * level
        prefix = "├─ " if level > 0 else ""
        lines.append(f"{indent}{prefix}{node.title}")

        for child in node.children:
            self._add_structure_lines(child, lines, level + 1)

    def extract_all_images(self, root_node: XMindNode) -> List[Tuple[str, bytes, str]]:
        """提取所有图片"""
        images: List[Tuple[str, bytes, str]] = []
        self._collect_images(root_node, images)
        return images

    def _collect_images(
        self, node: XMindNode, images: List[Tuple[str, bytes, str]]
    ) -> None:
        """收集图片"""
        for img in node.images:
            images.append((img["id"], img["data"], img.get("type", "png")))

        for child in node.children:
            self._collect_images(child, images)
