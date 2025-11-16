from django.urls import path
from .views import upload_and_extract_text


urlpatterns = [
     path('', upload_and_extract_text, name='upload_image'),
]

