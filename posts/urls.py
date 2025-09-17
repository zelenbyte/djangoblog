from django.urls import path
from . import views

# -------------------------------------------------------------------
# URL patterns for the posts app
# -------------------------------------------------------------------
urlpatterns = [
    path("", views.home, name="home"),  # Homepage showing posts
    path("post/<slug:slug>/", views.post_detail, name="post_detail"),  # Single post detail
    path("category/<slug:slug>/", views.category_posts, name="category_posts"),  # Posts filtered by category
    path("tag/<slug:slug>/", views.tag_posts, name="tag_posts"),  # Posts filtered by tag
    path("search/", views.search, name="search"),  # Search results page
]
