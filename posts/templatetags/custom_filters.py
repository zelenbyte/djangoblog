from django import template
from django.utils import timezone

register = template.Library()

# -------------------------------------------------------------------
# Custom template filters
# -------------------------------------------------------------------

@register.filter
def simple_timesince_parts(value):
    """
    Returns a tuple (number, unit, 'ago') to render time differences
    separately in templates.
    
    Example:
        (5, "hours", "ago")
    
    Args:
        value (datetime): The past datetime to compare against now.

    Returns:
        tuple or None: (number, unit, 'ago') or None if value is invalid.
    """
    if not value:
        return None

    now = timezone.now()
    diff = now - value

    seconds = diff.total_seconds()
    minutes = seconds // 60
    hours = minutes // 60
    days = diff.days
    months = days // 30
    years = days // 365

    # Determine the appropriate unit
    if seconds < 60:
        return (0, "just now", "")
    elif minutes < 60:
        return (int(minutes), "min", "ago")
    elif hours < 24:
        return (int(hours), "hour" + ("s" if hours > 1 else ""), "ago")
    elif days < 30:
        return (int(days), "day" + ("s" if days > 1 else ""), "ago")
    elif months < 12:
        return (int(months), "month" + ("s" if months > 1 else ""), "ago")
    else:
        return (int(years), "year" + ("s" if years > 1 else ""), "ago")
