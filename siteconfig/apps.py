from django.apps import AppConfig

class SiteconfigConfig(AppConfig):
    """
    Configuration for the siteconfig app.
    """
    default_auto_field = "django.db.models.BigAutoField"
    name = "siteconfig"
    verbose_name = "Settings"  # Display name in Django admin
