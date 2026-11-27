"""Was passiert, wenn das Template (noch) fehlt?"""
import time
from openhab import Rules
from verbindung import verbinden

rules = Rules(verbinden())
print(rules.createRule({"uid": "rest-ohne-template", "name": "Regel ohne Template",
                        "templateUID": "gibt-es-nicht", "configuration": {"x": "1"}}))
time.sleep(1)
r = rules.getRule("rest-ohne-template")
print("templateState:", r.get("templateState"))
print("Status:", r["status"])
print("Module:", len(r["triggers"]), len(r["conditions"]), len(r["actions"]))
print(rules.deleteRule("rest-ohne-template"))
