from django import forms
from .models import Comment

# -------------------------------------------------------------------
# Form for submitting comments
# -------------------------------------------------------------------
class CommentForm(forms.ModelForm):
    """
    Form to submit a comment for a post.
    Only includes the content field with a styled textarea.
    """
    class Meta:
        model = Comment
        fields = ["content"]
        widgets = {
            "content": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 3,
                    "placeholder": "Write your comment here..."
                }
            ),
        }
