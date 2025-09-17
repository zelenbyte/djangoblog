from django.db import models
from django.urls import reverse
from posts.models import Category, Tag  # Reuse existing models

class NavbarLink(models.Model):
    """
    Model representing a navigation bar link.
    Supports custom URLs, category links, tag links, and dropdown nesting.
    """
    LINK_TYPES = [
        ("url", "Custom URL"),
        ("category", "Category"),
        ("tag", "Tag"),
    ]

    title = models.CharField(max_length=100)
    link_type = models.CharField(max_length=20, choices=LINK_TYPES)
    url = models.URLField(blank=True, null=True)
    category = models.ForeignKey(Category, blank=True, null=True, on_delete=models.SET_NULL)
    tag = models.ForeignKey(Tag, blank=True, null=True, on_delete=models.SET_NULL)
    order = models.PositiveIntegerField(default=0)

    # Self-referential field to support dropdowns
    parent = models.ForeignKey(
        "self",
        blank=True,
        null=True,
        related_name="children",
        on_delete=models.CASCADE,
        help_text="Set a parent link to nest this under a dropdown"
    )

    class Meta:
        ordering = ["order"]

    def get_link(self):
        """
        Returns the URL this link should point to based on its type.
        """
        if self.link_type == "url" and self.url:
            return self.url
        elif self.link_type == "category" and self.category:
            return reverse("category_posts", args=[self.category.slug])
        elif self.link_type == "tag" and self.tag:
            return reverse("tag_posts", args=[self.tag.slug])
        return "#"

    def __str__(self):
        """Display the title in admin and other interfaces."""
        return self.title
