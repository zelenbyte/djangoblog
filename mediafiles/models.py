from django.db import models
from PIL import Image
import os
from django.utils.html import format_html

class MediaFile(models.Model):
    """
    Model to store uploaded media files with optional image processing.
    """
    file = models.FileField(upload_to="media_files/", blank=True, null=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Media File"
        verbose_name_plural = "Media Files"

    def save(self, *args, **kwargs):
        """Save file and process if it's an image."""
        super().save(*args, **kwargs)
        if self.file and self.is_image():
            self.resize_and_crop(self.file.path)

    def is_image(self):
        """Check if uploaded file is an image based on file extension."""
        ext = os.path.splitext(self.file.name)[1].lower()
        return ext in [".jpg", ".jpeg", ".png", ".webp"]

    def resize_and_crop(self, image_path, target_size=(1200, 800)):
        """
        Resize and center-crop image to a specific size.
        Removes transparency and optimizes file.
        """
        try:
            img = Image.open(image_path)
            img = img.convert("RGB")  # remove transparency if PNG

            width, height = img.size
            target_width, target_height = target_size
            src_ratio = width / height
            target_ratio = target_width / target_height

            # Crop image to match target ratio
            if src_ratio > target_ratio:
                new_width = int(target_ratio * height)
                left = (width - new_width) // 2
                img = img.crop((left, 0, left + new_width, height))
            else:
                new_height = int(width / target_ratio)
                top = (height - new_height) // 2
                img = img.crop((0, top, width, top + new_height))

            # Resize to target size
            img = img.resize(target_size, Image.Resampling.LANCZOS)

            # Save optimized image
            img.save(image_path, optimize=True, quality=85)

        except Exception as e:
            print(f"⚠️ Could not resize/crop media file {image_path}: {e}")

    def __str__(self):
        """Display the filename or placeholder text."""
        return os.path.basename(self.file.name) if self.file else "No File"

    @property
    def file_type(self):
        """Return a human-readable type for filtering and display."""
        if not self.file:
            return "Unknown"

        ext = os.path.splitext(self.file.name)[1].lower()
        if ext in [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp"]:
            return "Image"
        elif ext in [".mp4", ".mov", ".avi", ".mkv", ".webm"]:
            return "Video"
        elif ext in [".mp3", ".wav", ".ogg", ".flac"]:
            return "Audio"
        elif ext in [".pdf"]:
            return "PDF"
        elif ext in [".doc", ".docx"]:
            return "Document"
        elif ext in [".zip", ".rar", ".tar", ".gz"]:
            return "Archive"
        else:
            return "Other"

    def file_type_icon(self):
        """Return an icon + label for admin display."""
        mapping = {
            "Image": "🖼️",
            "Video": "🎥",
            "Audio": "🎵",
            "PDF": "📄",
            "Document": "📝",
            "Archive": "📦",
            "Other": "📁",
            "Unknown": "❓",
        }
        icon = mapping.get(self.file_type, "📁")
        return f"{icon} {self.file_type}"

    file_type_icon.short_description = "File Type"
    file_type_icon.admin_order_field = "file"

    def file_link(self):
        """Return a clickable link to the uploaded file."""
        if self.file:
            return format_html(
                '<a href="{}" target="_blank">{}</a>', self.file.url, os.path.basename(self.file.name)
            )
        return "No file"

    file_link.short_description = "File"
