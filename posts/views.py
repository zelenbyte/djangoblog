from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse
from django.db.models import Q, F
from django.core.paginator import Paginator
from .models import Post, Category, Tag, Comment
from siteconfig.models import get_site_settings
from .forms import CommentForm

# -------------------------------------------------------------------
# Homepage view
# -------------------------------------------------------------------
def home(request):
    """
    Display the homepage with the featured post and a paginated list of posts.
    """
    settings = get_site_settings()

    # Get featured post (or fallback to latest post)
    featured_post = Post.objects.filter(featured=True).first()
    if not featured_post:
        featured_post = Post.objects.order_by("-created_at").first()

    # Exclude the featured post from the main list
    posts_list = Post.objects.exclude(id=featured_post.id) if featured_post else Post.objects.all()
    posts_list = posts_list.order_by("-created_at")

    # Pagination
    paginator = Paginator(posts_list, settings.posts_per_page or 5)
    page_number = request.GET.get("page")
    posts = paginator.get_page(page_number)

    return render(request, "posts/home.html", {
        "featured_post": featured_post,
        "posts": posts,
    })

# -------------------------------------------------------------------
# Post detail view
# -------------------------------------------------------------------
def post_detail(request, slug):
    """
    Display a single post along with approved comments.
    Handles new comment submissions including replies.
    """
    post = get_object_or_404(Post, slug=slug)
    settings = get_site_settings()

    # Increment views safely
    Post.objects.filter(pk=post.pk).update(views=F("views") + 1)
    post.refresh_from_db()

    comments = post.comments.filter(approved=True).select_related("user").prefetch_related("replies")
    form = CommentForm(request.POST or None)

    if request.method == "POST" and request.user.is_authenticated:
        if form.is_valid():
            parent_id = request.POST.get("parent_id")
            parent_obj = Comment.objects.filter(id=parent_id, post=post).first() if parent_id else None

            comment = form.save(commit=False)
            comment.post = post
            comment.user = request.user
            comment.parent = parent_obj
            if settings and settings.auto_approve_comments:
                comment.approved = True
            comment.save()
            return redirect(reverse("post_detail", args=[post.slug]))

    return render(request, "posts/post_detail.html", {
        "post": post,
        "comments": comments,
        "form": form,
    })

# -------------------------------------------------------------------
# Category posts view
# -------------------------------------------------------------------
def category_posts(request, slug):
    """
    Display posts filtered by category with pagination.
    """
    category = get_object_or_404(Category, slug=slug)
    posts_list = Post.objects.filter(category=category).order_by("-created_at")

    settings = get_site_settings()
    paginator = Paginator(posts_list, settings.posts_per_page or 5)
    page_number = request.GET.get("page")
    posts = paginator.get_page(page_number)

    return render(request, "posts/category_posts.html", {"category": category, "posts": posts})

# -------------------------------------------------------------------
# Tag posts view
# -------------------------------------------------------------------
def tag_posts(request, slug):
    """
    Display posts filtered by tag with pagination.
    """
    tag = get_object_or_404(Tag, slug=slug)
    posts_list = Post.objects.filter(tags=tag).order_by("-created_at")

    settings = get_site_settings()
    paginator = Paginator(posts_list, settings.posts_per_page or 5)
    page_number = request.GET.get("page")
    posts = paginator.get_page(page_number)

    return render(request, "posts/tag_posts.html", {"tag": tag, "posts": posts})

# -------------------------------------------------------------------
# Post list view (alternative homepage)
# -------------------------------------------------------------------
def post_list(request):
    """
    Display all posts paginated (alternative view).
    """
    settings = get_site_settings()
    posts = Post.objects.all().order_by("-created_at")

    paginator = Paginator(posts, settings.posts_per_page)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    return render(request, "posts/home.html", {"page_obj": page_obj})

# -------------------------------------------------------------------
# Search view
# -------------------------------------------------------------------
def search(request):
    """
    Search posts by title or content and display paginated results.
    """
    query = request.GET.get("q", "")
    results_list = Post.objects.none()

    if query:
        results_list = Post.objects.filter(
            Q(title__icontains=query) | Q(content__icontains=query)
        ).order_by("-created_at")

    settings = get_site_settings()
    paginator = Paginator(results_list, settings.posts_per_page or 5)
    page_number = request.GET.get("page")
    results = paginator.get_page(page_number)

    return render(request, "posts/search_results.html", {
        "query": query,
        "results": results,
    })
