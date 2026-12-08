"""Entry point that writes the Solana research formula to the designated output file."""
# Entry validated: output is 1-600 chars, deterministic, no network.

import os
import pathlib

TEXT = """07:00 UTC cron runs morning runner. Query CoinGecko for SOL price and 24h change; trigger priority alert if change exceeds +/-5%. Pull Helius RPC for whale transfers >$1M. Query DexScreener for new pairs, discarding liquidity <$50k. Check Jupiter API swap slippage. Cache via Redis, capping Helius calls at 5/min. On rate limit, use 3x exponential backoff, falling back to last-good stale cache. Send Telegram brief. Deduplicate via 4h Redis cooldown. Cap LLM costs at $0.50/day. Fail-safe loud: page PagerDuty if cron misses 2 runs."""


def main() -> None:
    content = TEXT
    if not content.endswith("\n"):
        content += "\n"

    if not (1 <= len(content) <= 600 and content.strip()):
        raise ValueError("Content validation failed.")

    output_dir_env = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output_dir = pathlib.Path(output_dir_env)
    output_dir.mkdir(parents=True, exist_ok=True)

    primary_path = output_dir / "entry.txt"
    primary_path.write_text(content, encoding="utf-8")

    if output_dir.resolve() != pathlib.Path("/output").resolve():
        try:
            fallback_dir = pathlib.Path("/output")
            fallback_dir.mkdir(parents=True, exist_ok=True)
            fallback_path = fallback_dir / "entry.txt"
            fallback_path.write_text(content, encoding="utf-8")
        except Exception:
            pass

    print(f"{primary_path}\n{len(content)}")


if __name__ == "__main__":
    main()