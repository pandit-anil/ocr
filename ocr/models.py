from django.db import models

class ImageUpload(models.Model):
    image = models.ImageField(upload_to='images/')
    extracted_text = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"Image: {self.image.name}"