line="BTC closes tomorrow at $51,200 as spot ETF inflows carry it through the $50,000 breakout."
assert 1<=len(line)<=160
open('/output/entry.txt','w').write(line)
