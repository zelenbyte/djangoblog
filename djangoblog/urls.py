from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.shortcuts import render
from django.views.static import serve

# -------------------------------------------------------------------
# URL patterns for the project
# -------------------------------------------------------------------
urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("posts.urls")),       # Blog posts app
    path("", include("users.urls")),       # User management app
    path("tinymce/", include("tinymce.urls")),  # Rich text editor
]

# -------------------------------------------------------------------
# Serve media files
# -------------------------------------------------------------------

if settings.DEBUG:
    # Development: serve media with Django’s static helper
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
else:
    # Production (fallback): use serve() — not recommended for large sites
    if settings.MEDIA_URL and settings.MEDIA_ROOT:
        urlpatterns += [
            path(
                f'{settings.MEDIA_URL.lstrip("/") }<path:path>',
                serve,
                {'document_root': settings.MEDIA_ROOT},
            )
        ]

# -------------------------------------------------------------------
# Custom error pages
# -------------------------------------------------------------------

def custom_page_not_found(request, exception):
    """Render custom 404 page."""
    return render(request, "404.html", {"status_code": 404}, status=404)

def custom_server_error(request):
    """Render custom 500 page."""
    return render(request, "500.html", {"status_code": 500}, status=500)

handler404 = "djangoblog.urls.custom_page_not_found"
handler500 = "djangoblog.urls.custom_server_error"
