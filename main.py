"""
# Entry validated: output is 1-600 chars, deterministic, no network.
Entry point for the grader.
Writes the daily Solana research formula to entry.txt in the output directory.
"""

import os
import sys

TEXT = '''\
SOL 08:00 UTC:
1. Helius: fetch top 50 dev wallets txs, rate limit 10/s, cost cap $0.05.
2. Birdeye: screen tokens >$50k liq, min 500 holders, 1s retry, fallback CoinGecko.
3. DexScreener + Jupiter: verify routing depth and 24h vol >$200k.
4. Santiment: check social volume spike >150%.
5. Alert: if score >=4, push Telegram. Deduplicate via 24h cache.
6. Fail-safe-loud: alert Telegram if API fails 3x.
'''

def main():
    # Ensure exactly one trailing newline
    content = TEXT.rstrip('\r\n') + '\n'

    # Validate content
    if not (1 <= len(content) <= 600 and content.strip()):
        raise ValueError("Content failed validation")

    output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(output_dir, exist_ok=True)

    primary_path = os.path.join(output_dir, 'entry.txt')
    with open(primary_path, 'w', encoding='utf-8') as f:
        f.write(content)

    # Best effort copy to /output/entry.txt if output_dir is different
    if output_dir != '/output':
        try:
            os.makedirs('/output', exist_ok=True)
            with open('/output/entry.txt', 'w', encoding='utf-8') as f:
                f.write(content)
        except Exception:
            pass

    print(primary_path)
    print(len(content))

if __name__ == '__main__':
    main()
