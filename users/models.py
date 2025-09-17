from django.db import models
from django.contrib.auth.models import User
from PIL import Image


class Profile(models.Model):
    """User profile with avatar support."""
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    avatar = models.ImageField(
        upload_to="avatars/",
        default="avatars/default.png",
        blank=True,
        null=True
    )

    def save(self, *args, **kwargs):
        """Resize avatar on save, keeping aspect ratio, max width 500px."""
        super().save(*args, **kwargs)  # Save first to ensure file exists

        if self.avatar and self.avatar.name != "avatars/default.png":
            avatar_path = self.avatar.path
            try:
                img = Image.open(avatar_path)

                # Resize only if width exceeds max_width
                max_width = 500
                if img.width > max_width:
                    ratio = max_width / float(img.width)
                    new_height = int(img.height * ratio)
                    img = img.resize((max_width, new_height), Image.Resampling.LANCZOS)
                    img.save(avatar_path, optimize=True, quality=85)
            except Exception as e:
                print(f"⚠️ Could not resize avatar {avatar_path}: {e}")

    def __str__(self):
        return f"{self.user.username}'s Profile"
