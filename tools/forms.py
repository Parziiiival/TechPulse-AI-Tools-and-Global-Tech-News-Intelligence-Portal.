from django import forms
from .models import Tool


class ToolForm(forms.ModelForm):
    """Form for creating and updating Tool instances."""
    
    class Meta:
        model = Tool
        fields = ['name', 'company', 'category', 'is_trending']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Tool Name'}),
            'company': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Company Name'}),
            'category': forms.Select(attrs={'class': 'form-control'}),
            'is_trending': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }
