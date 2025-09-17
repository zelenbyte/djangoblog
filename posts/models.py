from django.db import models
from django.contrib.auth.models import User
from django.utils.text import slugify
from mediafiles.models import MediaFile
from PIL import Image
from tinymce.models import HTMLField

# -------------------------------------------------------------------
# Comment model
# -------------------------------------------------------------------
class Comment(models.Model):
    """
    Represents a comment on a post.
    Supports threaded replies via the 'parent' field.
    """
    post = models.ForeignKey("Post", on_delete=models.CASCADE, related_name="comments")
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    approved = models.BooleanField(default=False)
    parent = models.ForeignKey(
        "self",
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="replies",
        help_text="Set this if the comment is a reply to another comment."
    )

    class Meta:
        ordering = ["created_at"]

    def __str__(self):
        return f"Comment by {self.user.username} on {self.post}"

    def is_parent(self):
        """Check if this comment is a top-level comment (not a reply)."""
        return self.parent is None

# -------------------------------------------------------------------
# Category model
# -------------------------------------------------------------------
class Category(models.Model):
    name = models.CharField(max_length=50, unique=True)
    slug = models.SlugField(max_length=100, unique=True, blank=True)

    class Meta:
        verbose_name_plural = "Categories"

    def save(self, *args, **kwargs):
        """Automatically generate a unique slug from the category name."""
        if not self.slug:
            base_slug = slugify(self.name)[:90]
            slug = base_slug
            counter = 1
            while Category.objects.filter(slug=slug).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            self.slug = slug
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name

# -------------------------------------------------------------------
# Tag model
# -------------------------------------------------------------------
class Tag(models.Model):
    name = models.CharField(max_length=50, unique=True)
    slug = models.SlugField(max_length=100, unique=True, blank=True)

    def save(self, *args, **kwargs):
        """Automatically generate a unique slug from the tag name."""
        if not self.slug:
            base_slug = slugify(self.name)[:90]
            slug = base_slug
            counter = 1
            while Tag.objects.filter(slug=slug).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            self.slug = slug
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name

# -------------------------------------------------------------------
# Post model
# -------------------------------------------------------------------
class Post(models.Model):
    """
    Represents a blog post.
    Supports featured posts, image uploads, media library images, categories, tags, and view counting.
    """
    title = models.CharField(max_length=100)
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    content = HTMLField()
    image = models.ImageField(upload_to="post_images", blank=True, null=True)
    media_image = models.ForeignKey(MediaFile, on_delete=models.SET_NULL, null=True, blank=True)
    author = models.ForeignKey(User, on_delete=models.CASCADE, default=1)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
    tags = models.ManyToManyField(Tag, blank=True, related_name="posts")
    featured = models.BooleanField(default=False, help_text="Set this post as the featured post")
    views = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        """Automatically generate a slug and ensure only one featured post exists."""
        if not self.slug:
            base_slug = slugify(self.title)[:180]  # keep under max length
            slug = base_slug
            counter = 1
            while Post.objects.filter(slug=slug).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            self.slug = slug

        # Ensure only one featured post
        if self.featured:
            Post.objects.filter(featured=True).exclude(pk=self.pk).update(featured=False)

        super().save(*args, **kwargs)

        # Resize images after saving
        if self.image:
            self.resize_image(self.image.path)
        if self.media_image and self.media_image.file:
            self.resize_image(self.media_image.file.path)

    def resize_image(self, image_path, target_size=(1200, 800)):
        """
        Resize & crop the image to the target size (center-crop).
        Optimizes the image for storage and display.
        """
        try:
            img = Image.open(image_path)
            img = img.convert("RGB")

            width, height = img.size
            target_width, target_height = target_size
            src_ratio = width / height
            target_ratio = target_width / target_height

            if src_ratio > target_ratio:
                # Crop left/right
                new_width = int(target_ratio * height)
                left = (width - new_width) // 2
                img = img.crop((left, 0, left + new_width, height))
            else:
                # Crop top/bottom
                new_height = int(width / target_ratio)
                top = (height - new_height) // 2
                img = img.crop((0, top, width, top + new_height))

            img = img.resize(target_size, Image.Resampling.LANCZOS)
            img.save(image_path, optimize=True, quality=85)

        except Exception as e:
            print(f"⚠️ Could not resize/crop image {image_path}: {e}")

    def __str__(self):
        return self.title
