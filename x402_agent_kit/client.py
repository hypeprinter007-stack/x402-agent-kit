"""
PayableClient -- a thin wrapper around x402's httpx client.

Handles 402 Payment Required responses automatically: the client
intercepts the 402, signs a USDC payment on Base, and retries.
Works with any x402-enabled API.
"""

from __future__ import annotations

from typing import Any, Dict, Optional

from eth_account import Account
from x402.clients.httpx import x402HttpxClient
from x402.crypto.evm import EthAccountSigner, ExactEvmScheme


class PayableClient:
    """HTTP client that pays for APIs using x402 USDC on Base.

    Usage::

        client = PayableClient("0xYOUR_PRIVATE_KEY")
        resp = await client.get("https://api.signalfuse.co/signal/BTC")
        print(resp.json())
    """

    def __init__(
        self,
        wallet_private_key: str,
        base_url: Optional[str] = None,
    ) -> None:
        account = Account.from_key(wallet_private_key)
        signer = EthAccountSigner(account)
        scheme = ExactEvmScheme(signer)
        self._client = x402HttpxClient(scheme)
        self._base_url = (base_url or "").rstrip("/")

    def _url(self, path: str) -> str:
        if path.startswith("http://") or path.startswith("https://"):
            return path
        return f"{self._base_url}/{path.lstrip('/')}"

    async def get(
        self,
        url: str,
        params: Optional[Dict[str, Any]] = None,
    ):
        """Send a GET request. Returns an httpx.Response."""
        return await self._client.get(self._url(url), params=params)

    async def post(
        self,
        url: str,
        json: Optional[Dict[str, Any]] = None,
    ):
        """Send a POST request. Returns an httpx.Response."""
        return await self._client.post(self._url(url), json=json)
