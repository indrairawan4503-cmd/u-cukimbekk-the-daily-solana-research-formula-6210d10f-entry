"""The Sentinel — event-driven streaming + daily batch Solana research formula.

Writes the entry text to /output/entry.txt first, then a repo-root copy
guarded so a read-only repo never crashes the run. Stdlib only, no network.
"""

import os

ENTRY = (
    "THE SENTINEL: 1) STREAM: Helius webhooks + Yellowstone gRPC track SOL, "
    "top-20, whale wallets into Redis Streams. "
    "2) BATCH 00:00 UTC: Dune/Flipside SQL: TVL, volume, wallets; "
    "CoinGecko/Birdeye prices; LunarCrush; GPT-5 0-100 scores. "
    "3) TIERS: ACT = whale >$250k + price >4% + volume 2.5x 30d median, 30m; "
    "WATCH = one signal; else IGNORE. "
    "4) ROUTE: ACT: Discord + Twilio SMS; WATCH: Telegram; IGNORE: email digest. "
    "5) SUPPRESS: ACT cooldown 2h, WATCH 6h, hash dedup, digest batching. "
    "6) SURVIVE: retries w/ backoff, breaker at 3 failed fetches, dead-man "
    "switch, 30m no heartbeat, stale flagged STALE."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"),
                  "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass


if __name__ == "__main__":
    main()
