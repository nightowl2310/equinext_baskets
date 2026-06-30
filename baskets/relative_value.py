"""
Intern 1 — Relative Value (Own-History Mean Reversion).

Buy what's cheap vs its OWN history (most negative valuation z-score), confirmed
on more than one multiple, with trap guards (trend gate + quality/leverage gate).

SKELETON: fill in select(). Uses only ctx + shared primitives — never pull data
or redefine a primitive here.
"""
from __future__ import annotations
from equinext.backtest import Basket, Selection
from equinext.primitives import valuation_zscore, trend_above_ma


class RelativeValueBasket(Basket):
    name = "relative_value"

    def select(self, as_of, ctx) -> Selection:
        # TODO (Intern 1):
        #   for sym in ctx.universe(as_of):
        #     pe  = ctx.valuation_series(sym, end=as_of)["pe"]
        #     eve = ctx.valuation_series(sym, end=as_of)["ev_ebitda"]
        #     close = ctx.ohlcv(sym, <2y back>, as_of).set_index("date")["close"]
        #     if trend_above_ma(close, as_of, 200):            # not a falling knife
        #         z = (valuation_zscore(pe, as_of) + valuation_zscore(eve, as_of)) / 2
        #         score = -z                                   # more negative z = cheaper
        #   take top 25-30 by score, weight equal or by z-magnitude, return Selection.
        raise NotImplementedError("Relative Value select() — Intern 1 to implement.")
