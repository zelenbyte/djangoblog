from django.db.models import Count
from .models import Post, Category, Tag

def sidebar_data(request):
    """
    Context processor to provide sidebar data for templates:
      - Top 5 popular posts by views
      - Top 5 most commented posts
      - Top 5 categories with posts
      - Top 5 tags with posts
    """
    # Most popular posts (by views)
    popular_posts = Post.objects.filter(views__gt=0).order_by("-views")[:5]

    # Most commented posts (only include posts with at least 1 comment)
    commented_posts = (
        Post.objects.annotate(num_comments=Count("comments"))
        .filter(num_comments__gt=0)
        .order_by("-num_comments")[:5]
    )

    # Categories with post counts (only include categories with posts)
    categories = (
        Category.objects.annotate(num_posts=Count("post"))
        .filter(num_posts__gt=0)
        .order_by("-num_posts")[:5]
    )

    # Tags with post counts (only include tags with posts)
    tags = (
        Tag.objects.annotate(num_posts=Count("posts"))
        .filter(num_posts__gt=0)
        .order_by("-num_posts")[:5]
    )

    return {
        "popular_posts": popular_posts,
        "commented_posts": commented_posts,
        "categories": categories,
        "tags": tags,
    }
