# 2026-11-04: QuickBooks Online monthly list prices, read by the site owner on quickbooks.intuit.com/pricing
# (the page blocks automated reads): Simple Start $38, Essentials $75, Plus $115 per month. No annual price is modeled.
# 2026-12-19: re-read on Intuit's get-started page for the versus-cost pilot: Essentials $85, Plus $140,
# Advanced $340 added (user caps 1/3/5/25). Simple Start unchanged at $38.
TOOL_TIERS14 = {
 "quickbooks": [{"tier_name": "Simple Start", "base": 38, "perSeat": 0, "minSeats": 1, "api": True},
                {"tier_name": "Essentials", "base": 85, "perSeat": 0, "minSeats": 1, "api": True},
                {"tier_name": "Plus", "base": 140, "perSeat": 0, "minSeats": 1, "api": True},
                {"tier_name": "Advanced", "base": 340, "perSeat": 0, "minSeats": 1, "api": True}],
}
