from django.shortcuts import render
from .forms import ImageUploadForm
from .models import ImageUpload
import easyocr
from PIL import Image

# --- LOAD EASYOCR READERS ONCE ---
# South Asian languages
SA_LANGUAGES = ['en', 'hi', 'ne']
READER = easyocr.Reader(SA_LANGUAGES)

# Chinese (simplified)
CHINESE_READER = easyocr.Reader(['ch_sim','en'])

def upload_and_extract_text(request):
    extracted_text = ""
    image_instance = None

    if request.method == 'POST':
        form = ImageUploadForm(request.POST, request.FILES)
        if form.is_valid():
            # Save the image to display later
            image_instance = form.save()
            image_path = image_instance.image.path

            try:
                # Optional: resize large images for faster OCR
                img = Image.open(image_path)
                img.thumbnail((1024, 1024))
                img.save(image_path)

                # Try South Asian languages first
                result = READER.readtext(image_path, detail=0, paragraph=True)

                # If no text, try Chinese reader
                if not result:
                    result = CHINESE_READER.readtext(image_path, detail=0, paragraph=True)

                # Join extracted lines
                extracted_text = "\n".join(result)

                # Save extracted text to model
                image_instance.extracted_text = extracted_text
                image_instance.save()

            except Exception as e:
                extracted_text = f"Error during OCR: {e}"

    else:
        form = ImageUploadForm()

    return render(request, 'upload_image.html', {
        'form': form,
        'extracted_text': extracted_text,
        'image_instance': image_instance
    })



# 1st

# from django.shortcuts import render, redirect
# from django.conf import settings
# from PIL import Image
# import pytesseract
# import os
# from .forms import ImageUploadForm
# from .models import ImageUpload
# import easyocr

# def upload_and_extract_text(request):
#     extracted_text = ""
#     image_instance = None

#     if request.method == 'POST':
#         form = ImageUploadForm(request.POST, request.FILES)
#         if form.is_valid():
#             image_instance = form.save()
#             image_path = image_instance.image.path

#             try:
#                 reader = easyocr.Reader(['en'])
#                 result = reader.readtext(image_path, detail=0)
#                 extracted_text = "\n".join(result)

#                 image_instance.extracted_text = extracted_text
#                 image_instance.save()

#             except Exception as e:
#                 extracted_text = f"Error during OCR: {e}"

#     else:
#         form = ImageUploadForm()

#     return render(request, 'upload_image.html', {
#         'form': form,
#         'extracted_text': extracted_text,
#         'image_instance': image_instance
#     })


# 2nd


#  In your views.py


# def upload_and_extract_text(request):
#     extracted_text = ""
#     image_instance = None

#     if request.method == 'POST':
#         form = ImageUploadForm(request.POST, request.FILES)
#         if form.is_valid():
#             image_instance = form.save(commit=False)
#             image_instance.save()  # save image first

#             image_path = image_instance.image.path

#             try:
#                 img = Image.open(image_path)
#                 extracted_text = pytesseract.image_to_string(img)

#                 image_instance.extracted_text = extracted_text
#                 image_instance.save()

#             except Exception as e:
#                 extracted_text = f"Error during OCR: {e}"

#     else:
#         form = ImageUploadForm()

#     return render(request, 'upload_image.html', {
#         'form': form,
#         'extracted_text': extracted_text,
#         'image_instance': image_instance
#     })
