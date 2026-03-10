# my_custom_app/match_report/match_report.py
# my_custom_app/match_report/match_report.py
import frappe


# ──────────────────────────────────────────────────────────────────────────────
#  CALLED FROM: Lost Item — after_insert / on_update
#  Logic: Lost Item.item_name == Found Item.item_name
#  Result: Both statuses → Matched, employee notified
# ──────────────────────────────────────────────────────────────────────────────

# my_custom_app/match_report/match_report.py
import frappe
from frappe.model.document import Document


class MatchReport(Document):

    def on_update(self):
        update_statuses(self)


def update_statuses(doc, method=None):
    """
    When Match Report status changes:
      Matched  → Lost Item status = Matched,  Found Item status = Matched
      Returned → Lost Item status = Returned, Found Item status = Returned
    """

    if doc.status == "Matched":
        if doc.lost_item:
            frappe.db.set_value("Lost Item", doc.lost_item, "status", "Matched")
        if doc.found_item:
            frappe.db.set_value("Found Item", doc.found_item, "status", "Matched")
        frappe.db.commit()

    elif doc.status == "Returned":
        if doc.lost_item:
            frappe.db.set_value("Lost Item", doc.lost_item, "status", "Returned")
        if doc.found_item:
            frappe.db.set_value("Found Item", doc.found_item, "status", "Returned")
        frappe.db.commit()
           
           
           



