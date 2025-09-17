from .models import NavbarLink

def navbar_links(request):
    """
    Context processor to provide top-level navigation links to all templates.

    Returns:
        dict: Contains 'navbar_links' with top-level NavbarLink objects
              (including prefetching their child links).
    """
    # Fetch top-level links (no parent) and prefetch children for efficiency
    links = NavbarLink.objects.filter(parent__isnull=True).order_by("order").prefetch_related("children")
    return {"navbar_links": links}
