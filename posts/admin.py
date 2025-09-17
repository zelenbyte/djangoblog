from django.contrib import admin
from .models import Post, Category, Tag, Comment
from django.utils.html import format_html
from django import forms

# -------------------------------------------------------------------
# Custom ModelForm for Post to enforce image selection rules
# -------------------------------------------------------------------
class PostAdminForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = "__all__"

    def clean(self):
        """
        Ensure that only one image source is selected:
        either uploaded image or media library image.
        """
        cleaned_data = super().clean()
        image = cleaned_data.get("image")
        media_image = cleaned_data.get("media_image")

        if image and media_image:
            raise forms.ValidationError(
                "Please choose either an uploaded image OR a media library image, not both."
            )
        return cleaned_data

# -------------------------------------------------------------------
# Admin for Comments
# -------------------------------------------------------------------
@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ("user", "post", "created_at", "approved")
    list_filter = ("approved", "created_at")
    search_fields = ("content", "user__username", "post__title")
    actions = ["approve_comments", "disapprove_comments"]

    def approve_comments(self, request, queryset):
        """Approve selected comments."""
        updated = queryset.update(approved=True)
        self.message_user(request, f"{updated} comment(s) approved.")
    approve_comments.short_description = "Approve selected comments"

    def disapprove_comments(self, request, queryset):
        """Disapprove selected comments."""
        updated = queryset.update(approved=False)
        self.message_user(request, f"{updated} comment(s) disapproved.")
    disapprove_comments.short_description = "Disapprove selected comments"

# -------------------------------------------------------------------
# Admin for Category
# -------------------------------------------------------------------
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {"slug": ("name",)}
    search_fields = ("name",)

# -------------------------------------------------------------------
# Admin for Tag
# -------------------------------------------------------------------
@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    prepopulated_fields = {"slug": ("name",)}
    search_fields = ("name",)

# -------------------------------------------------------------------
# Admin for Post
# -------------------------------------------------------------------
@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    form = PostAdminForm
    list_display = ("title", "author", "category", "created_at", "thumbnail", "featured")
    list_filter = ("author", "category", "tags", "created_at", "featured")   # Filter sidebar
    search_fields = ("title", "content")
    prepopulated_fields = {"slug": ("title",)}
    filter_horizontal = ("tags",)  # Better UI for tags
    readonly_fields = ("views",)
    list_editable = ("featured",)

    def thumbnail(self, obj):
        """
        Show a small image preview in admin list.
        Prefer direct upload first, then media library image.
        """
        if obj.image and obj.image.url:
            return format_html(
                '<img src="{}" style="max-height: 60px; max-width: 100%;" />', obj.image.url
            )
        elif obj.media_image and obj.media_image.file:
            return format_html(
                '<img src="{}" style="max-height: 60px; max-width: 100%;" />', obj.media_image.file.url
            )
        return "—"
    thumbnail.short_description = "Image"

    class Media:
        js = ("admin/js/image_preview.js",)
