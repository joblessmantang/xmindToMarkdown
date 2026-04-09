"""批量转换主程序"""

import os
import sys
import argparse
import logging
from glob import glob
from pathlib import Path
from typing import Dict, List, Optional, Tuple

try:
    from tqdm import tqdm
except ImportError:
    tqdm = None

from .config import Config
from .xmind_parser import XMindParser, XMindNode
from .markdown_generator import MarkdownGenerator
from .image_handler import ImageHandler


class ConversionResult:
    """转换结果"""

    def __init__(
        self,
        input_file: str,
        output_file: str,
        success: bool,
        title: str = "",
        images_count: int = 0,
        error: Optional[str] = None,
    ):
        self.input_file = input_file
        self.output_file = output_file
        self.success = success
        self.title = title
        self.images_count = images_count
        self.error = error

    def __repr__(self) -> str:
        status = "✓" if self.success else "✗"
        return f"{status} {self.title or os.path.basename(self.input_file)}"


class BatchConverter:
    """批量转换器"""

    def __init__(self, config_path: Optional[str] = None):
        self.config = Config(config_path)
        self.parser = XMindParser()
        self.generator = MarkdownGenerator(
            format_type=self.config.get("output.format", "standard"),
            heading_style=self.config.get("markdown.heading_style", "atx"),
            bullet_marker=self.config.get("markdown.bullet_marker", "-"),
            include_timestamps=self.config.get("markdown.include_timestamps", True),
            include_metadata=self.config.get("markdown.include_metadata", True),
        )
        self.image_handler = ImageHandler(self.config)
        self.results: List[ConversionResult] = []

        self._setup_logging()

    def _setup_logging(self) -> None:
        """设置日志"""
        logging.basicConfig(
            level=logging.INFO,
            format="%(asctime)s - %(levelname)s - %(message)s",
            handlers=[logging.StreamHandler()],
        )
        self.logger = logging.getLogger(__name__)

    def convert_file(
        self,
        input_path: str,
        output_path: Optional[str] = None,
        upload_images: bool = False,
        save_images: bool = True,
    ) -> ConversionResult:
        """转换单个文件"""
        try:
            self.logger.info(f"正在解析: {input_path}")
            root_node = self.parser.parse_file(input_path)
            title = self.parser.get_title()

            if not output_path:
                output_path = self._generate_output_path(input_path)

            os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)

            images = self.generator.extract_all_images(root_node)
            image_urls: Dict[str, str] = {}

            if save_images or upload_images:
                self.logger.info(f"发现 {len(images)} 张图片")

                if upload_images and self.config.image_upload_enabled:
                    self.logger.info("正在上传图片...")
                    if tqdm:
                        image_urls = self.image_handler.batch_upload(
                            images,
                            on_progress=lambda i, t: print(f"  上传进度: {i}/{t}"),
                        )
                    else:
                        image_urls = self.image_handler.batch_upload(images)
                else:
                    images_folder = os.path.join(
                        os.path.dirname(output_path),
                        self.config.local_image_folder.strip("./"),
                    )
                    raw_urls = self.image_handler.save_images_locally(images, images_folder)
                    # 转换为相对于 md 文件的相对路径
                    md_dir = os.path.dirname(output_path) or "."
                    for img_id, abs_path in raw_urls.items():
                        rel_path = os.path.relpath(abs_path, md_dir)
                        image_urls[img_id] = rel_path.replace("\\", "/")

            markdown_content = self.generator.generate_with_images(
                root_node, image_urls, title
            )

            with open(output_path, "w", encoding="utf-8") as f:
                f.write(markdown_content)

            self.logger.info(f"转换完成: {output_path}")

            result = ConversionResult(
                input_file=input_path,
                output_file=output_path,
                success=True,
                title=title,
                images_count=len(images),
            )
            self.results.append(result)
            return result

        except Exception as e:
            self.logger.error(f"转换失败: {e}")
            result = ConversionResult(
                input_file=input_path,
                output_file=output_path or "",
                success=False,
                error=str(e),
            )
            self.results.append(result)
            return result

    def batch_convert(
        self,
        input_folder: Optional[str] = None,
        output_folder: Optional[str] = None,
        pattern: str = "*.xmind",
        recursive: bool = False,
        upload_images: bool = False,
    ) -> List[ConversionResult]:
        """批量转换"""
        input_folder = input_folder or self.config.input_folder
        output_folder = output_folder or self.config.output_folder

        xmind_files = self._find_xmind_files(input_folder, pattern, recursive)

        if not xmind_files:
            self.logger.warning(f"未找到匹配的文件: {pattern} 在 {input_folder}")
            return []

        self.logger.info(f"找到 {len(xmind_files)} 个 XMind 文件")

        self.results.clear()

        iterator = tqdm(xmind_files, desc="转换进度") if tqdm else xmind_files

        for xmind_file in iterator:
            output_path = self._generate_output_path(
                xmind_file, input_folder, output_folder
            )
            self.convert_file(xmind_file, output_path, upload_images=upload_images)

        return self.results

    def _find_xmind_files(
        self, folder: str, pattern: str, recursive: bool
    ) -> List[str]:
        """查找 XMind 文件"""
        if recursive:
            search_pattern = os.path.join(folder, "**", pattern)
            return glob(search_pattern, recursive=True)
        else:
            search_pattern = os.path.join(folder, pattern)
            return glob(search_pattern)

    def _generate_output_path(
        self,
        input_path: str,
        input_folder: Optional[str] = None,
        output_folder: Optional[str] = None,
    ) -> str:
        """生成输出路径"""
        filename = os.path.basename(input_path)
        name_without_ext = os.path.splitext(filename)[0]

        if input_folder and output_folder:
            relative_path = os.path.relpath(input_path, input_folder)
            output_path = os.path.join(output_folder, relative_path)
            output_path = os.path.splitext(output_path)[0] + ".md"
        else:
            output_path = os.path.join(
                output_folder or self.config.output_folder,
                name_without_ext + ".md",
            )

        return output_path

    def get_summary(self) -> Dict[str, any]:
        """获取转换摘要"""
        total = len(self.results)
        success = sum(1 for r in self.results if r.success)
        failed = total - success
        total_images = sum(r.images_count for r in self.results if r.success)
        failed_images = len(self.image_handler.get_failed_uploads())

        return {
            "total": total,
            "success": success,
            "failed": failed,
            "total_images": total_images,
            "failed_images": failed_images,
            "success_rate": f"{(success / total * 100):.1f}%" if total > 0 else "0%",
        }

    def print_summary(self) -> None:
        """打印转换摘要"""
        summary = self.get_summary()
        print("\n" + "=" * 50)
        print("转换摘要")
        print("=" * 50)
        print(f"总文件数: {summary['total']}")
        print(f"成功转换: {summary['success']}")
        print(f"转换失败: {summary['failed']}")
        print(f"成功率: {summary['success_rate']}")
        print(f"图片总数: {summary['total_images']}")
        print(f"图片上传失败: {summary['failed_images']}")
        print("=" * 50)

        if summary["failed"] > 0:
            print("\n失败文件:")
            for result in self.results:
                if not result.success:
                    print(f"  - {result.input_file}: {result.error}")


def main():
    """主函数"""
    parser = argparse.ArgumentParser(description="XMind 转 Markdown 工具")
    parser.add_argument("-i", "--input", help="输入文件夹或文件路径")
    parser.add_argument("-o", "--output", help="输出文件夹路径")
    parser.add_argument("-p", "--pattern", default="*.xmind", help="文件匹配模式")
    parser.add_argument("-r", "--recursive", action="store_true", help="递归搜索子文件夹")
    parser.add_argument("-u", "--upload", action="store_true", help="上传图片到图床")
    parser.add_argument("-c", "--config", help="配置文件路径")
    parser.add_argument("-v", "--verbose", action="store_true", help="详细输出")

    args = parser.parse_args()

    converter = BatchConverter(config_path=args.config)

    if args.verbose:
        converter.logger.setLevel(logging.DEBUG)

    if args.input and os.path.isfile(args.input):
        result = converter.convert_file(
            args.input,
            output_path=args.output,
            upload_images=args.upload,
        )
        if result.success:
            print(f"转换成功: {result.output_file}")
            if result.images_count > 0:
                print(f"包含 {result.images_count} 张图片")
        else:
            print(f"转换失败: {result.error}")
            sys.exit(1)
    else:
        input_folder = args.input or converter.config.input_folder
        output_folder = args.output or converter.config.output_folder

        converter.batch_convert(
            input_folder=input_folder,
            output_folder=output_folder,
            pattern=args.pattern,
            recursive=args.recursive,
            upload_images=args.upload,
        )
        converter.print_summary()


if __name__ == "__main__":
    main()
