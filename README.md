# 🏆 Sports Image Classifier

A full-stack **Django web application** that classifies **100 sports** from user-uploaded images using a pre-trained **EfficientNetB0** deep learning model.

![Demo](https://github.com/JeevaganesanM/sports-image-classifier/raw/main/static/images/demo-screenshot.png)

> 🔍 *“Classifying sports from pixels — powered by TensorFlow and Django.”*

## 🌟 Features
- ✅ Drag & drop image upload
- ✅ Real-time AI prediction with confidence score
- ✅ Clean, responsive UI with sports-themed backgrounds
- ✅ “Report Incorrect Prediction” feedback system
- ✅ Loading spinner for better UX

## 🛠️ Tech Stack
- **Backend**: Django (Python 3.11)
- **AI Model**: TensorFlow 2.15 + EfficientNetB0
- **Frontend**: Bootstrap 5, HTML/CSS
- **Dataset**: [100 Sports Image Classification (Kaggle)](https://www.kaggle.com/datasets/gpiosenka/sports-classification)

## ▶️ Run Locally
```bash
git clone https://github.com/JeevaganesanM/sports-image-classifier.git
cd sports-image-classifier
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # Mac/Linux
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver