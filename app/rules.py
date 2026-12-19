"""Deterministic helpers for this product, built stage by stage by the coding agent from the mold.

Each helper is a pure function registered in HELPERS with a one-line doc. The runtime model calls them
for every calculation instead of doing arithmetic itself. A helper is registered only after it passed
the examiner's checks (which the builder never sees). This file starts empty on purpose.
"""

from __future__ import annotations

from typing import Any, Callable

HELPERS: dict[str, dict[str, Any]] = {}


def helper(doc: str) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    def wrap(fn: Callable[..., Any]) -> Callable[..., Any]:
        HELPERS[fn.__name__] = {"fn": fn, "doc": doc}
        return fn
    return wrap

import datetime  # noqa: E402,F401
import math  # noqa: E402,F401


# --- stage: is_thursday_cutoff_met ---
@helper("Returns true if the change request for a Thursday box is made before Tuesday 18:00.")
def is_thursday_cutoff_met(day_of_week: str, hour: int, minute: int) -> bool:
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    try:
        current_day_index = days.index(day_of_week)
    except ValueError:
        return False

    cutoff_day_index = days.index("Tuesday")

    if current_day_index < cutoff_day_index:
        return True
    elif current_day_index == cutoff_day_index:
        return (hour, minute) < (18, 0)
    else:
        return False


# --- stage: is_saturday_cutoff_met ---
@helper("Returns true if the change request for a Saturday box is made before Thursday 18:00.")
def is_saturday_cutoff_met(day_of_week: str, hour: int, minute: int) -> bool:
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    try:
        current_day_index = days.index(day_of_week)
    except ValueError:
        return False

    thursday_index = days.index("Thursday")

    if current_day_index < thursday_index:
        return True
    elif current_day_index == thursday_index:
        if hour < 18 or (hour == 18 and minute == 0):
            # Wait, the example says Thursday 17:59 is true, 18:00 is false.
            # So hour < 18, or (hour == 18 and minute == 0) -> 18:00 is false.
            return hour < 18
        return False
    else:
        return False


# --- stage: can_swap_meal ---
@helper("Returns true if the target meal contains no allergens declared by the subscription.")
def can_swap_meal(target_meal_allergens: list, subscription_allergens: list) -> bool:
    return not any(allergen in subscription_allergens for allergen in target_meal_allergens)


# --- stage: get_missing_item_refund_amount ---
@helper("Returns the exact refund amount in cents for a missing item.")
def get_missing_item_refund_amount(item_price_cents: int) -> int:
    return item_price_cents
