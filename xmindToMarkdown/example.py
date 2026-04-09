"""XMind to Markdown Converter 示例

运行方式: python example.py
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from src import BatchConverter


def main():
    # 创建转换器
    converter = BatchConverter()

    # 单文件转换示例
    print("=" * 60)
    print("单文件转换示例")
    print("=" * 60)

    # 确保示例文件存在
    example_xmind = os.path.join(os.path.dirname(__file__), "input", "example.xmind")
    if os.path.exists(example_xmind):
        result = converter.convert_file(
            example_xmind,
            output_path="output/example_converted.md",
            upload_images=False,  # 设置为 True 以启用图片上传
        )
        print(f"结果: {result}")
        print(f"标题: {result.title}")
        print(f"图片数量: {result.images_count}")
    else:
        print(f"示例文件不存在: {example_xmind}")
        print("请将您的 .xmind 文件放入 input 文件夹中")

    print("\n" + "=" * 60)
    print("批量转换示例")
    print("=" * 60)

    # 批量转换示例
    results = converter.batch_convert(
        input_folder="input",
        output_folder="output",
        pattern="*.xmind",
        recursive=False,
        upload_images=False,
    )

    # 打印摘要
    converter.print_summary()

    # 显示成功转换的文件
    print("\n成功转换的文件:")
    for result in results:
        if result.success:
            print(f"  ✓ {result.title} -> {result.output_file}")


if __name__ == "__main__":
    main()
