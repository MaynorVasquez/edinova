import frappe


def has_app_permission():
    """Muestra Edinova en la pantalla de apps solo a quien puede usar la sincronización."""
    if not frappe.session.user or frappe.session.user == "Guest":
        return False
    return bool(frappe.has_permission("Edinova Sincronizar Ordenes de Venta", "read"))
