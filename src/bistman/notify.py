"""Dahili bildirim/yazma arayüzü — FakeNotifier (test ve simülasyon için).

BIST-Man doğrudan harici bildirim (Telegram/push) göndermez. Grafik alarmı
anında KAP bağlamını ana sisteme sağlamak için yerel arşivi kullanır.
"""

from __future__ import annotations

import logging
from dataclasses import dataclass, field
from typing import Protocol


class Notifier(Protocol):
    async def send(self, message: str, *, key: str) -> bool: ...


async def send_checked(notifier: Notifier, message: str, *, key: str) -> bool:
    """Yan etki sınırı: bir başarısız mesaj diğerlerini engellemez. İptal yayılır."""
    try:
        return await notifier.send(message, key=key) is True
    except Exception as exc:
        logging.getLogger(__name__).warning("Gönderim onaylanmadı: %s (%s)", key, type(exc).__name__)
        return False


@dataclass
class FakeNotifier:
    """Test/replay için: hiçbir yere göndermez, gönderilenleri kaydeder."""

    sent: list[tuple[str, str]] = field(default_factory=list)
    fail: bool = False

    async def send(self, message: str, *, key: str) -> bool:
        if self.fail:
            return False
        self.sent.append((key, message))
        return True

    @property
    def count(self) -> int:
        return len(self.sent)
