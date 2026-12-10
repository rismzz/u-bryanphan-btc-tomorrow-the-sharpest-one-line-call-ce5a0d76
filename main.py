TARGET_CLOSE = 51200
BREAKOUT_LEVEL = 50000

call = (
    "BTC closes tomorrow at $"
    + f"{TARGET_CLOSE:,}"
    + " as spot ETF inflows carry it through the $"
    + f"{BREAKOUT_LEVEL:,}"
    + " breakout."
)

assert 1 <= len(call) <= 160

output_path = "/output/entry.txt"
with open(output_path, "w") as handle:
    handle.write(call)
