from .models import SiteSettings

def site_settings(request):
    """
    Context processor to provide site-wide settings to templates.
    Returns the first SiteSettings instance or None if it doesn't exist.
    """
    try:
        settings = SiteSettings.objects.first()
    except SiteSettings.DoesNotExist:
        settings = None

    return {"site_settings": settings}
