"""Dahili bildirim/yazma arayüzü testleri — FakeNotifier ve send_checked."""

import asyncio

from bistman.notify import FakeNotifier, send_checked


def test_fake_notifier_records_and_can_fail() -> None:
    async def run() -> None:
        ok = FakeNotifier()
        assert await ok.send("a", key="k1") is True
        assert ok.count == 1 and ok.sent[0] == ("k1", "a")

        bad = FakeNotifier(fail=True)
        assert await bad.send("a", key="k1") is False
        assert bad.count == 0

    asyncio.run(run())


def test_send_checked_handles_exception_safely() -> None:
    class ExplodingNotifier:
        async def send(self, message: str, *, key: str) -> bool:
            raise RuntimeError("Ağ veya servis hatası")

    async def run() -> None:
        result = await send_checked(ExplodingNotifier(), "test", key="k_err")
        assert result is False

    asyncio.run(run())
