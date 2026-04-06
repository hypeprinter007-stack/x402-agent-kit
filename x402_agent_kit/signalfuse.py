"""
SignalFuse convenience layer.

Pre-configured PayableClient pointed at https://api.signalfuse.co --
the reference x402-enabled trading signal API.
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional

from .client import PayableClient

SIGNALFUSE_BASE = "https://api.signalfuse.co"


class SignalFuse:
    """High-level client for the SignalFuse trading signal API.

    Usage::

        sf = SignalFuse("0xYOUR_PRIVATE_KEY")
        signal = await sf.get_signal("BTC")
        print(signal)
    """

    def __init__(self, wallet_key: str) -> None:
        self._client = PayableClient(wallet_key, base_url=SIGNALFUSE_BASE)

    async def get_signal(self, symbol: str) -> Dict[str, Any]:
        """Fetch the latest trading signal for *symbol* (e.g. 'BTC')."""
        resp = await self._client.get(f"/signal/{symbol}")
        resp.raise_for_status()
        return resp.json()

    async def get_regime(self) -> Dict[str, Any]:
        """Fetch the current macro regime classification."""
        resp = await self._client.get("/regime")
        resp.raise_for_status()
        return resp.json()

    async def get_sentiment(self, symbol: str) -> Dict[str, Any]:
        """Fetch sentiment data for *symbol*."""
        resp = await self._client.get(f"/sentiment/{symbol}")
        resp.raise_for_status()
        return resp.json()

    async def get_batch(
        self, symbols: Optional[List[str]] = None
    ) -> Dict[str, Any]:
        """Fetch signals for multiple symbols at once."""
        params: Dict[str, Any] = {}
        if symbols:
            params["symbols"] = ",".join(symbols)
        resp = await self._client.get("/batch", params=params)
        resp.raise_for_status()
        return resp.json()
