from django.contrib import admin
from django.http import HttpResponseRedirect
from django.urls import reverse
from .models import SiteSettings

# -------------------------------------------------------------------
# Admin interface for SiteSettings
# -------------------------------------------------------------------
@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    list_display = ("site_name", "posts_per_page")  # Show key fields

    def has_add_permission(self, request):
        """
        Prevent creation of more than one SiteSettings instance.
        """
        return not SiteSettings.objects.exists()

    def changelist_view(self, request, extra_context=None):
        """
        Redirect to the edit page if a settings object already exists.
        """
        obj = SiteSettings.objects.first()
        if obj:
            return HttpResponseRedirect(
                reverse("admin:siteconfig_sitesettings_change", args=[obj.id])
            )
        return super().changelist_view(request, extra_context)

    def has_delete_permission(self, request, obj=None):
        """
        Completely disable deletion of SiteSettings.
        """
        return False

    def changeform_view(self, request, object_id=None, form_url="", extra_context=None):
        """
        Remove "Save and continue editing" and "Save and add another" buttons
        for a cleaner admin experience.
        """
        extra_context = extra_context or {}
        extra_context["show_save_and_continue"] = False
        extra_context["show_save_and_add_another"] = False
        return super().changeform_view(request, object_id, form_url, extra_context)
