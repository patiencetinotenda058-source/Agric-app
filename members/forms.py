from django import forms

from .models import FarmerStory


class FarmerStoryForm(forms.ModelForm):
    class Meta:
        model = FarmerStory
        fields = ['name', 'location', 'crop', 'question', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Your name'}),
            'location': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Your district or village'}),
            'crop': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Crop name (e.g. maize)'}),
            'question': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'What do you need help with?'}),
            'message': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Share your story, challenge, or result'}),
        }
