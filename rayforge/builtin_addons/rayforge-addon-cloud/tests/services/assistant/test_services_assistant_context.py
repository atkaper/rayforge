"""Tests for local context collection and redaction."""

from __future__ import annotations

import logging

import pytest
from raycloud.services.assistant import context as context_module


class _FakeConfig:
    machine = None

    def __init__(self, data: dict) -> None:
        self._data = data

    def to_dict(self) -> dict:
        return dict(self._data)


class _FakeAddon:
    def __init__(self, display_name: str, name: str) -> None:
        self.metadata = _FakeMetadata(display_name, name)


class _FakeMetadata:
    def __init__(self, display_name: str, name: str) -> None:
        self.display_name = display_name
        self.name = name


class _FakeAddonManager:
    def __init__(self, loaded: dict, disabled: dict) -> None:
        self.loaded_addons = loaded
        self.disabled_addons = disabled


class _FakeProvider:
    def __init__(self, name: str, enabled: bool) -> None:
        self.name = name
        self.enabled = enabled


class _FakeAIService:
    def __init__(
        self, providers: dict, default_provider_id: str | None
    ) -> None:
        self.providers = providers
        self.default_provider_id = default_provider_id


class _FakeContext:
    def __init__(
        self,
        config: _FakeConfig,
        addon_mgr: _FakeAddonManager,
        ai_service: _FakeAIService,
    ) -> None:
        self.config = config
        self.addon_mgr = addon_mgr
        self.ai_service = ai_service


def _collect(
    monkeypatch: pytest.MonkeyPatch,
    *,
    config: _FakeConfig | None = None,
    addons: _FakeAddonManager | None = None,
    ai: _FakeAIService | None = None,
    records: list[logging.LogRecord] | None = None,
) -> str:
    context = _FakeContext(
        config or _FakeConfig({"machine": "CO2", "speed": 100}),
        addons
        or _FakeAddonManager(
            {"sketcher": _FakeAddon("Sketcher", "sketcher")},
            {
                "ai": _FakeAddon(
                    "AI Workpiece Generator", "ai_workpiece_generator"
                )
            },
        ),
        ai
        or _FakeAIService(
            {"p1": _FakeProvider("OpenAI", True)}, default_provider_id="p1"
        ),
    )
    monkeypatch.setattr(context_module, "get_context", lambda: context)
    formatter = logging.Formatter("%(message)s")
    monkeypatch.setattr(context_module, "get_ui_formatter", lambda: formatter)
    monkeypatch.setattr(
        context_module, "get_ui_log_records", lambda: list(records or [])
    )
    return context_module.collect_context()


def test_collect_context_redacts_secrets_and_lists_state(monkeypatch):
    record = logging.LogRecord(
        "test",
        logging.ERROR,
        __file__,
        1,
        "token github_pat_abc123 for api_key=topsecret",
        (),
        None,
    )
    record.log_category = "ERROR"
    config = _FakeConfig(
        {
            "machine": "CO2",
            "api_key": "secret-api-key",
            "nested": {"license_key": "secret-license"},
        }
    )

    output = _collect(monkeypatch, config=config, records=[record])

    assert "secret-api-key" not in output
    assert "secret-license" not in output
    assert "github_pat_" not in output
    assert "topsecret" not in output
    assert "***" in output
    assert "Enabled: Sketcher" in output
    assert "Disabled: AI Workpiece Generator" in output
    assert "OpenAI (enabled, default)" in output


def test_collect_context_handles_no_providers_or_disabled_addons(monkeypatch):
    output = _collect(
        monkeypatch,
        addons=_FakeAddonManager({}, {}),
        ai=_FakeAIService({}, default_provider_id=None),
    )

    assert "AI providers:\nNone configured" in output
    assert "Enabled: none" in output
    assert "Disabled: none" in output
