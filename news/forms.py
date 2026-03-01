from django import forms
from .models import News


class NewsForm(forms.ModelForm):
    """Form for creating and updating News instances."""
    
    class Meta:
        model = News
        fields = ['title', 'content', 'tool', 'author', 'status']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'News Title'}),
            'content': forms.Textarea(attrs={'class': 'form-control', 'rows': 6, 'placeholder': 'News Content'}),
            'tool': forms.Select(attrs={'class': 'form-control'}),
            'author': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Author Name'}),
            'status': forms.Select(attrs={'class': 'form-control'}),
        }
