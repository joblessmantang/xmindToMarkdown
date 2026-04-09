"""图片处理和上传模块"""

import os
import hashlib
import requests
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional, Tuple, Any
from .config import Config


class ImageHandler:
    """图片处理和上传处理器"""

    def __init__(self, config: Config):
        self.config = config
        self.uploaded_urls: Dict[str, str] = {}
        self.failed_uploads: List[Dict[str, Any]] = []

    def save_local(
        self,
        image_data: bytes,
        image_id: str,
        base_folder: Optional[str] = None,
    ) -> str:
        """保存图片到本地"""
        folder = base_folder or self.config.local_image_folder
        os.makedirs(folder, exist_ok=True)

        image_hash = hashlib.md5(image_data).hexdigest()[:8]
        filename = f"{image_id}_{image_hash}.png"
        filepath = os.path.join(folder, filename)

        with open(filepath, "wb") as f:
            f.write(image_data)

        return filepath

    def upload_image(
        self,
        image_data: bytes,
        image_id: str,
        provider: Optional[str] = None,
    ) -> Optional[str]:
        """上传单张图片"""
        provider = provider or self.config.image_provider

        uploaders = {
            "local": self._upload_to_local,
            "smms": self._upload_to_smms,
            "imgur": self._upload_to_imgur,
            "github": self._upload_to_github,
        }

        uploader = uploaders.get(provider)
        if uploader:
            try:
                url = uploader(image_data, image_id)
                if url:
                    self.uploaded_urls[image_id] = url
                    return url
            except Exception as e:
                self.failed_uploads.append({
                    "id": image_id,
                    "error": str(e),
                    "timestamp": datetime.now().isoformat(),
                })

        return None

    def _upload_to_local(self, image_data: bytes, image_id: str) -> Optional[str]:
        """上传到本地"""
        filepath = self.save_local(image_data, image_id)
        prefix = self.config.image_prefix
        return f"{prefix}{os.path.basename(filepath)}"

    def _upload_to_smms(self, image_data: bytes, image_id: str) -> Optional[str]:
        """上传到 SM.MS 图床"""
        token = self.config.smms_token
        if not token:
            raise ValueError("SM.MS token 未配置")

        url = "https://sm.ms/api/v2/upload"
        files = {"smfile": (f"{image_id}.png", image_data, "image/png")}
        headers = {"Authorization": token}

        response = requests.post(url, files=files, headers=headers, timeout=30)
        result = response.json()

        if result.get("success"):
            return result.get("data", {}).get("url")
        elif "imgurl" in result.get("data", {}):
            return result["data"]["imgurl"]

        raise Exception(result.get("msg", "上传失败"))

    def _upload_to_imgur(self, image_data: bytes, image_id: str) -> Optional[str]:
        """上传到 Imgur 图床"""
        client_id = self.config.imgur_client_id
        if not client_id:
            raise ValueError("Imgur Client ID 未配置")

        import base64
        url = "https://api.imgur.com/3/image"
        headers = {"Authorization": f"Client-ID {client_id}"}
        data = {"image": base64.b64encode(image_data).decode("utf-8"), "type": "base64"}

        response = requests.post(url, headers=headers, data=data, timeout=30)
        result = response.json()

        if result.get("success"):
            return result["data"]["link"]

        raise Exception(result.get("data", {}).get("error", "上传失败"))

    def _upload_to_github(self, image_data: bytes, image_id: str) -> Optional[str]:
        """上传到 GitHub"""
        token = self.config.get("image_upload.github_token")
        repo = self.config.get("image_upload.github_repo")

        if not token or not repo:
            raise ValueError("GitHub token 或仓库未配置")

        parts = repo.split("/")
        if len(parts) != 2:
            raise ValueError("GitHub 仓库格式应为 owner/repo")

        owner, repo_name = parts
        branch = self.config.get("image_upload.github_branch", "main")

        folder = self.config.get("output.image_prefix", "images/").strip("/")
        filename = f"{image_id}_{hashlib.md5(image_data).hexdigest()[:8]}.png"
        path = f"{folder}/{filename}"

        url = f"https://api.github.com/repos/{owner}/{repo_name}/contents/{path}"
        import base64
        content = base64.b64encode(image_data).decode("utf-8")

        headers = {
            "Authorization": f"token {token}",
            "Accept": "application/vnd.github.v3+json",
        }
        data = {
            "message": f"Upload image {filename}",
            "content": content,
            "branch": branch,
        }

        response = requests.put(url, headers=headers, json=data, timeout=30)

        if response.status_code in (201, 200):
            result = response.json()
            return result.get("content", {}).get("download_url")

        raise Exception(f"上传失败: {response.status_code}")

    def batch_upload(
        self,
        images: List[Tuple[str, bytes, str]],
        provider: Optional[str] = None,
        on_progress: Optional[callable] = None,
    ) -> Dict[str, str]:
        """批量上传图片"""
        results: Dict[str, str] = {}

        for i, (img_id, data, img_type) in enumerate(images):
            try:
                url = self.upload_image(data, img_id, provider)
                if url:
                    results[img_id] = url
            except Exception as e:
                self.failed_uploads.append({
                    "id": img_id,
                    "error": str(e),
                })

            if on_progress:
                on_progress(i + 1, len(images))

        return results

    def save_images_locally(
        self,
        images: List[Tuple[str, bytes, str]],
        output_folder: Optional[str] = None,
    ) -> Dict[str, str]:
        """批量保存图片到本地"""
        results: Dict[str, str] = {}
        folder = output_folder or self.config.local_image_folder

        for img_id, data, img_type in images:
            filepath = self.save_local(data, img_id, folder)
            results[img_id] = filepath

        return results

    def get_uploaded_url(self, image_id: str) -> Optional[str]:
        """获取已上传的图片 URL"""
        return self.uploaded_urls.get(image_id)

    def get_failed_uploads(self) -> List[Dict[str, Any]]:
        """获取上传失败的记录"""
        return self.failed_uploads.copy()

    def clear_results(self) -> None:
        """清除上传结果"""
        self.uploaded_urls.clear()
        self.failed_uploads.clear()


class ImageUploaderFactory:
    """图片上传器工厂"""

    @staticmethod
    def create(config: Config) -> ImageHandler:
        """创建图片处理器"""
        return ImageHandler(config)
