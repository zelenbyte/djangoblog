from django.db import models

class SiteSettings(models.Model):
    """
    Model to store site-wide configuration settings.
    Intended to be used as a singleton.
    """
    site_name = models.CharField(max_length=200, default="My Blog")
    posts_per_page = models.PositiveIntegerField(default=5)
    auto_approve_comments = models.BooleanField(default=False)

    class Meta:
        verbose_name = "Site Setting"
        verbose_name_plural = "Site Settings"

    def __str__(self):
        return "Site Settings"


# -------------------------------------------------------------------
# Helper function to always return a singleton instance
# -------------------------------------------------------------------
def get_site_settings():
    """
    Retrieve the singleton SiteSettings instance, creating it if necessary.
    """
    obj, created = SiteSettings.objects.get_or_create(id=1)
    return obj
