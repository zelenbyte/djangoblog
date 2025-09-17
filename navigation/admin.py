from django.contrib import admin
from .models import NavbarLink

# -------------------------------------------------------------------
# Admin configuration for NavbarLink
# -------------------------------------------------------------------
@admin.register(NavbarLink)
class NavbarLinkAdmin(admin.ModelAdmin):
    """
    Customize the Django admin interface for NavbarLink model.
    Includes inline ordering, filtering, and conditional fields.
    """
    list_display = ("title", "link_type", "parent", "order")
    list_editable = ("order",)  # Allow reordering directly in list view
    list_filter = ("link_type", "parent")  # Filters for easier navigation

    # Group fields in the admin form
    fieldsets = (
        (None, {
            "fields": ("title", "link_type", "parent", "order")
        }),
        ("Link Options", {
            "fields": ("url", "category", "tag")
        }),
    )

    # Include custom JavaScript for dynamic field visibility
    class Media:
        js = ("admin/js/navbarlink_admin.js",)
