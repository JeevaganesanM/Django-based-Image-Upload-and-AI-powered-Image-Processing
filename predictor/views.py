# predictor/views.py
import os
from django.shortcuts import render
from django.core.files.storage import default_storage
from PIL import Image
import numpy as np
from tensorflow.keras.preprocessing import image
from tensorflow.keras.applications.efficientnet import preprocess_input

from .models import UploadedImage
from .model_loader import get_model, get_labels  # ✅ Import functions

def upload_image(request):
    if request.method == 'POST':
        img_file = request.FILES['image']
        uploaded_img = UploadedImage(image=img_file)
        uploaded_img.save()

        # Load model and labels ONLY when needed
        model = get_model()          # ✅ Call function
        SPORTS_LABELS = get_labels() # ✅ Call function

        img_path = uploaded_img.image.path
        img = Image.open(img_path).convert('RGB')
        img = img.resize((224, 224))
        img_array = image.img_to_array(img)
        img_array = np.expand_dims(img_array, axis=0)
        img_array = preprocess_input(img_array)

        predictions = model.predict(img_array)  # ✅ Now 'model' is defined!
        predicted_class_idx = np.argmax(predictions[0])
        confidence = float(predictions[0][predicted_class_idx])
        predicted_sport = SPORTS_LABELS[predicted_class_idx]

        context = {
            'uploaded_image': uploaded_img,
            'predicted_sport': predicted_sport,
            'confidence': round(confidence * 100, 2),
        }
        return render(request, 'predictor/result.html', context)

    return render(request, 'predictor/upload.html')