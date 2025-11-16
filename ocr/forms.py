from django import forms
from .models import ImageUpload

class ImageUploadForm(forms.ModelForm):
    image = forms.ImageField(
        label='Select Image',
        widget=forms.ClearableFileInput(attrs={
            'class': 'form-control',
            'accept': 'image/*'
        })
    )

    class Meta:
        model = ImageUpload
        fields = ['image']
