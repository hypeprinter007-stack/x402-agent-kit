"""Minimal example: fetch a trading signal from SignalFuse via x402."""

import asyncio

from x402_agent_kit import SignalFuse

WALLET_KEY = "your-private-key"  # Base wallet with USDC


async def main():
    sf = SignalFuse(wallet_key=WALLET_KEY)
    signal = await sf.get_signal("BTC")
    print(signal)


if __name__ == "__main__":
    asyncio.run(main())
