from django.contrib import admin
from django.utils.html import format_html
from django import forms
from .models import MediaFile

# -------------------------------------------------------------------
# Custom filter for media file types
# -------------------------------------------------------------------
class FileTypeListFilter(admin.SimpleListFilter):
    title = "File Type"
    parameter_name = "file_type"

    def lookups(self, request, model_admin):
        """Options shown in the filter sidebar."""
        return [
            ("Image", "Image"),
            ("Video", "Video"),
            ("Audio", "Audio"),
            ("PDF", "PDF"),
            ("Document", "Document"),
            ("Archive", "Archive"),
            ("Other", "Other"),
        ]

    def queryset(self, request, queryset):
        """Filter the queryset based on selected file type."""
        if self.value():
            # Get IDs of objects matching the selected file type
            matching_ids = [obj.id for obj in queryset if obj.file_type == self.value()]
            return queryset.filter(id__in=matching_ids)
        return queryset

# -------------------------------------------------------------------
# Model form for MediaFile
# -------------------------------------------------------------------
class MediaFileForm(forms.ModelForm):
    class Meta:
        model = MediaFile
        fields = ["file"]

# -------------------------------------------------------------------
# Admin configuration for MediaFile
# -------------------------------------------------------------------
@admin.register(MediaFile)
class MediaFileAdmin(admin.ModelAdmin):
    form = MediaFileForm
    list_display = ("file_preview", "file_link", "file_type_icon", "uploaded_at")
    list_filter = (FileTypeListFilter, "uploaded_at")
    ordering = ("-uploaded_at",)
    search_fields = ("file",)
    readonly_fields = ("uploaded_at",)

    # -------------------------------
    # Display a small preview for images
    # -------------------------------
    def file_preview(self, obj):
        if obj.file and obj.file.name.lower().endswith((".png", ".jpg", ".jpeg", ".gif", ".webp")):
            return format_html(
                '<img src="{}" style="max-height:150px; max-width:100%;" />', obj.file.url
            )
        return "No preview"
    file_preview.short_description = "Preview"

    # -------------------------------
    # Include custom JavaScript for admin
    # -------------------------------
    class Media:
        js = ("admin/js/mediafile_preview.js",)
