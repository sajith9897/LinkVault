from django import forms
from .models import Bookmark


class BookmarkForm(forms.ModelForm):

    class Meta:
        model = Bookmark

        fields = ['title', 'url', 'description']

        widgets = {
            'title': forms.TextInput(attrs={
                'placeholder': 'e.g. Django Documentation'
            }),

            'url': forms.URLInput(attrs={
                'placeholder': 'https://example.com'
            }),

            'description': forms.Textarea(attrs={
                'placeholder': 'Add a note about this bookmark...',
                'rows': 4
            }),
        }