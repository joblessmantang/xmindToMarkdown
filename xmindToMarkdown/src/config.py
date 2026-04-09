"""配置管理模块"""

import json
import os
from pathlib import Path
from typing import Any, Dict, Optional


class Config:
    """配置管理类"""

    DEFAULT_CONFIG = {
        "image_upload": {
            "enabled": True,
            "provider": "local",
            "smms_token": "",
            "imgur_client_id": "",
            "github_token": "",
            "github_repo": "",
        },
        "output": {
            "format": "standard",
            "include_images": True,
            "image_prefix": "images/",
            "local_image_folder": "./images",
        },
        "batch": {
            "input_folder": "./input",
            "output_folder": "./output",
            "recursive": False,
            "file_pattern": "*.xmind",
        },
        "markdown": {
            "heading_style": "atx",
            "bullet_marker": "-",
            "include_timestamps": True,
            "include_metadata": True,
        },
    }

    def __init__(self, config_path: Optional[str] = None):
        self.config_path = config_path or self._get_default_config_path()
        self._config = self._load_config()

    def _get_default_config_path(self) -> str:
        return os.path.join(os.path.dirname(os.path.dirname(__file__)), "config.json")

    def _load_config(self) -> Dict[str, Any]:
        if not os.path.exists(self.config_path):
            self._create_default_config()
            return self.DEFAULT_CONFIG.copy()

        try:
            with open(self.config_path, "r", encoding="utf-8") as f:
                config = json.load(f)
                return self._merge_with_defaults(config)
        except (json.JSONDecodeError, IOError):
            return self.DEFAULT_CONFIG.copy()

    def _create_default_config(self) -> None:
        os.makedirs(os.path.dirname(self.config_path), exist_ok=True)
        with open(self.config_path, "w", encoding="utf-8") as f:
            json.dump(self.DEFAULT_CONFIG, f, indent=2, ensure_ascii=False)

    def _merge_with_defaults(self, config: Dict[str, Any]) -> Dict[str, Any]:
        merged = self.DEFAULT_CONFIG.copy()
        for key, value in config.items():
            if key in merged and isinstance(merged[key], dict) and isinstance(value, dict):
                merged[key] = {**merged[key], **value}
            else:
                merged[key] = value
        return merged

    def get(self, key: str, default: Any = None) -> Any:
        keys = key.split(".")
        value = self._config
        for k in keys:
            if isinstance(value, dict):
                value = value.get(k)
                if value is None:
                    return default
            else:
                return default
        return value

    def set(self, key: str, value: Any) -> None:
        keys = key.split(".")
        config = self._config
        for k in keys[:-1]:
            if k not in config:
                config[k] = {}
            config = config[k]
        config[keys[-1]] = value

    def save(self) -> None:
        with open(self.config_path, "w", encoding="utf-8") as f:
            json.dump(self._config, f, indent=2, ensure_ascii=False)

    @property
    def image_upload_enabled(self) -> bool:
        return self.get("image_upload.enabled", True)

    @property
    def image_provider(self) -> str:
        return self.get("image_upload.provider", "local")

    @property
    def smms_token(self) -> str:
        return self.get("image_upload.smms_token", "")

    @property
    def imgur_client_id(self) -> str:
        return self.get("image_upload.imgur_client_id", "")

    @property
    def local_image_folder(self) -> str:
        return self.get("output.local_image_folder", "./images")

    @property
    def image_prefix(self) -> str:
        return self.get("output.image_prefix", "images/")

    @property
    def input_folder(self) -> str:
        return self.get("batch.input_folder", "./input")

    @property
    def output_folder(self) -> str:
        return self.get("batch.output_folder", "./output")
