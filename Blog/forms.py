from django import forms
from .models import Blog

class BlogForm (forms.ModelForm):
    class Meta:
        model=Blog
        fields=["nom","description","image"]
        widgets={
            'nom':forms.TextInput(attrs={
                'class':'input w-full',
                'placeholder': 'Nom'
            }),
            'description':forms.Textarea(attrs={
                'class':'input w-full',
                'placeholder': 'description'
            }),
            'image':forms.ClearableFileInput(attrs={
                'class':'input w-full',
                'placeholder': 'Image du blog'
            })
        }