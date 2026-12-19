# Cost assumptions (editable demonstration assumptions)

Currency: INR (₹). All values are illustrative, not quotes from a real canteen.

- Overage cost per unsold unit = unit food cost. This assumes no salvage value.
- Underage cost per unit = max(selling price - unit food cost, 0) + shortage penalty.
- Critical fractile = underage / (underage + overage).
- Expected waste cost = leftover units × unit food cost.
- Expected lost-sales cost = shortage units × underage cost.
- Total modeled cost = waste cost + lost-sales cost.
- Horizon: one menu item in one meal service.

These are simplified decision assumptions. Validate with the canteen manager. They exclude labor, utilities, packaging, taxes, and any salvage/reuse value. Shelf-life hours are displayed as an operational constraint, but no automated safety judgement is made.
