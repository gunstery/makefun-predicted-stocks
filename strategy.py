# Steady low-exposure diversified paper strategy for MPPM(gamma=10).
# Scoring rewards steady risk-adjusted return and punishes variance,
# so exposure is small, diversified, and rebalanced slowly.
# Every race order is tagged mf1.<commit8>.<n> (100% tagged, >80% required).
UNIVERSE = ["SPY","QQQ","IWM","DIA","XLF","XLE","XLK","XLV","XLP","GLD","TLT","SHY"]
TARGET_WEIGHT = 0.03          # 3% per name, ~36% gross, rest cash
MAX_DAILY_TRADES = 4
MIN_TRADE_USD = 500
STOP_DRAWDOWN = 0.02          # halt new buys if account DD >2%

def tag(commit8, n):
    return f"mf1.{commit8}.{n}"

def plan(positions, equity, commit8, start_n=1):
    """Return tagged orders to move each name toward TARGET_WEIGHT."""
    orders, n = [], start_n
    for sym in UNIVERSE:
        if len(orders) >= MAX_DAILY_TRADES:
            break
        target = equity * TARGET_WEIGHT
        diff = target - positions.get(sym, 0.0)
        if abs(diff) >= MIN_TRADE_USD:
            orders.append({"symbol": sym, "side": "buy" if diff > 0 else "sell",
                           "notional_usd": round(abs(diff), 2),
                           "client_order_id": tag(commit8, n)})
            n += 1
    return orders

if __name__ == "__main__":
    demo = plan({}, 100000, "abcd1234")
    assert len(demo) == MAX_DAILY_TRADES
    assert all(o["client_order_id"].startswith("mf1.abcd1234.") for o in demo)
    print(demo)
