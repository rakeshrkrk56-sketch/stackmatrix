"""2026-12-19: Salesforce edition prices re-read on salesforce.com/sales/pricing for the versus-cost
pilot. The editions were renamed and repriced: Professional is now Pro Suite ($100/user/mo, annual
billing, unchanged), Enterprise is now Core ($195, was $165) and Unlimited is now Advanced ($395,
was $330); Starter Suite is $25 and Max $550. Edition names on pair pages stay as they are, because
Salesforce's developer documentation still uses them; the versus page uses the current names and
explains. Only the two stale prices move here."""
TOOL_TIERS33 = {
 "salesforce": [{"tier_name": "Starter", "base": 0, "perSeat": 25, "minSeats": 1, "api": False},
                {"tier_name": "Professional", "base": 0, "perSeat": 100, "minSeats": 1, "api": True},
                {"tier_name": "Enterprise", "base": 0, "perSeat": 195, "minSeats": 1, "api": True},
                {"tier_name": "Unlimited", "base": 0, "perSeat": 395, "minSeats": 1, "api": True}],
}
# The one summary that quotes the old Enterprise price.
SUMMARY33 = {"salesforce-and-slack": ("Enterprise edition or higher ($165/user/mo)",
                                      "Enterprise edition or higher ($195/user/mo; now sold as Core)")}
