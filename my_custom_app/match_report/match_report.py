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
from frappe.utils import today

class MatchReport(Document):
    pass


def update_statuses(doc, method=None):

    if doc.status == "Matched":
        if doc.lost_item:
            frappe.db.set_value("Lost Item", doc.lost_item, "status", "Matched")

        if doc.found_item:
            frappe.db.set_value("Found Item", doc.found_item, "status", "Matched")

    elif doc.status == "Returned":
        if doc.lost_item:
            frappe.db.set_value("Lost Item", doc.lost_item, "status", "Returned")

        if doc.found_item:
            frappe.db.set_value("Found Item", doc.found_item, "status", "Returned")


def update_match_report(doc, method=None):

    if doc.status == "Matched" and not doc.matched_date:
        frappe.db.set_value(doc.doctype, doc.name, "matched_date", today())

    if doc.status == "Returned" and not doc.returned_date:
        frappe.db.set_value(doc.doctype, doc.name, "returned_date", today())
    
                


