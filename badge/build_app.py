"""Assemble badge/ledger/__init__.py = app_body.py with the study's results embedded."""
import os
here = os.path.dirname(os.path.abspath(__file__))
body = open(os.path.join(here, "app_body.py")).read()
data = open(os.path.join(here, "..", "study", "results", "badge_data.py")).read()
open(os.path.join(here, "ledger", "__init__.py"), "w").write(body.replace("#DATA#", data))
print("built badge/ledger/__init__.py")
