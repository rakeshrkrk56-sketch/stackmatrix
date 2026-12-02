"""The latest price check, in one place. Every script that says when prices were last checked takes the date from here:
prices27.py (pair bylines, open data, About and homepage), pairfix.py (dateModified), hubs.py, hspro.py, research.py,
ui13.py and site16.py. Next check: add a pairdataNN.py with that day's findings and point the first import at it.
Which prices keep an older date (pricing pages that can't be read) and Zendesk's tiers come from pairdata27.py until a
later round changes them."""
from pairdata28 import DATE28 as DATE, TXT28 as TXT, TOOLS_REREAD28 as TOOLS_REREAD
from pairdata27 import (PAIRS27 as PAIRS, OLDER27 as OLDER, PARTLY27 as PARTLY, MAKE27 as MAKE, TIERS27 as TIERS,
                        exceptions27 as exceptions, reread27 as reread)
