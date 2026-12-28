"""Collect local context that helps the assistant answer accurately."""

from __future__ import annotations

import json
import logging
import re
from collections.abc import Mapping
from pathlib import Path
from typing import TYPE_CHECKING, Any

import rayforge
from rayforge.context import get_context
from rayforge.logging_setup import (
    UILogFilter,
    get_ui_formatter,
    get_ui_log_records,
)

if TYPE_CHECKING:
    from rayforge.context import RayforgeContext
    from rayforge.core.addon_mgr.addon import Addon

logger = logging.getLogger(__name__)

MAX_CONTEXT_CHARS = 24_000
MAX_LOGS = 100
_SECRET_PARTS = ("api_key", "license_key", "password", "secret", "token")
_TOKEN_RE = re.compile(r"github_pat_[A-Za-z0-9_]+")
_BEARER_RE = re.compile(r"(?i)(bearer\s+)\S+")
_API_KEY_RE = re.compile(r"(?i)(api[_ -]?key\s*[=:]\s*)\S+")


def collect_context() -> str:
    """Builds a bounded, secret-redacted description of this installation."""
    sections: list[str] = [
        f"Rayforge version: {rayforge.__version__ or 'unknown'}"
    ]
    try:
        context = get_context()
        config = context.config
        sections.append(
            "Application configuration:\n" + _json(_redact(config.to_dict()))
        )
        if config.machine is not None:
            sections.append(
                "Current machine:\n" + _json(_redact(config.machine.to_dict()))
            )
        addon_summary = _addon_summary(context)
        if addon_summary:
            sections.append(addon_summary)
        ai_summary = _ai_summary(context)
        if ai_summary:
            sections.append(ai_summary)
    except Exception:
        logger.debug("Could not collect application context", exc_info=True)

    logs = _recent_logs()
    if logs:
        sections.append("Recent log messages:\n" + logs)
    return "\n\n".join(sections)[:MAX_CONTEXT_CHARS]


def _addon_names(addons: Mapping[str, Addon]) -> list[str]:
    return sorted(
        addon.metadata.display_name or addon.metadata.name
        for addon in addons.values()
    )


def _addon_summary(context: RayforgeContext) -> str:
    """Lists enabled and disabled addons without exposing file paths."""
    manager = context.addon_mgr
    enabled = _addon_names(manager.loaded_addons)
    disabled = _addon_names(manager.disabled_addons)
    return (
        "Addons:\n"
        f"Enabled: {', '.join(enabled) or 'none'}\n"
        f"Disabled: {', '.join(disabled) or 'none'}"
    )


def _ai_summary(context: RayforgeContext) -> str:
    """Lists configured AI providers without exposing credentials."""
    service = context.ai_service
    configs = service.providers
    if not configs:
        return "AI providers:\nNone configured"
    default_id = service.default_provider_id
    entries = []
    for provider_id, config in configs.items():
        status = "enabled" if config.enabled else "disabled"
        if provider_id == default_id:
            status += ", default"
        entries.append(f"{config.name or provider_id} ({status})")
    return "AI providers:\n" + "\n".join(sorted(entries))


def _recent_logs() -> str:
    formatter = get_ui_formatter()
    if formatter is None:
        return ""
    ui_filter = UILogFilter()
    lines = [
        _redact_text(formatter.format(record))
        for record in list(get_ui_log_records())
        if ui_filter.filter(record)
    ][-MAX_LOGS:]
    return "\n".join(lines)


def _json(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, default=str, indent=2)


def _redact(value: Any) -> Any:
    if isinstance(value, dict):
        cleaned: dict[str, Any] = {}
        for key, item in value.items():
            name = str(key).lower()
            if any(part in name for part in _SECRET_PARTS):
                cleaned[str(key)] = "***"
            else:
                cleaned[str(key)] = _redact(item)
        return cleaned
    if isinstance(value, list):
        return [_redact(item) for item in value]
    if isinstance(value, tuple):
        return [_redact(item) for item in value]
    if isinstance(value, Path):
        return str(value)
    return value


def _redact_text(text: str) -> str:
    text = _TOKEN_RE.sub("***", text)
    text = _BEARER_RE.sub(r"\1***", text)
    return _API_KEY_RE.sub(r"\1***", text)
