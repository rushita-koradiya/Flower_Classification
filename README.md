# 🌸 Flower Classification Using Deep Learning

<p align="center">
  <b>An image-classification application built with Deep Learning and Streamlit</b>
</p>

<p align="center">
  <a href="https://github.com/rushita-koradiya/Flower_Classification">
    <img src="https://img.shields.io/badge/GitHub-Repository-181717?logo=github" alt="GitHub Repository">
  </a>
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Deep%20Learning-Image%20Classification-8A2BE2" alt="Deep Learning">
  <img src="https://img.shields.io/badge/Framework-TensorFlow%20%2F%20Keras-FF6F00?logo=tensorflow&logoColor=white" alt="TensorFlow / Keras">
  <img src="https://img.shields.io/badge/Interface-Streamlit-FF4B4B?logo=streamlit&logoColor=white" alt="Streamlit">
</p>

---

## 📌 Project Overview

Flower Classification is a deep-learning project that identifies the category of a flower from an input image. A custom Convolutional Neural Network (CNN) is trained on labelled flower images to learn visual patterns, and it predicts the most likely flower category for a new image.

A Streamlit interface makes the model accessible through a simple web application: users upload a flower image, preview it, and view the predicted category together with the confidence score and per-class probabilities.

---

## 🎯 Project Objectives

- Build an image-classification model using deep learning.
- Prepare and preprocess flower images for model training.
- Train and evaluate a CNN to recognize five flower categories.
- Save the trained model and load it for prediction on new images.
- Create an interactive application using Streamlit.
- Expose a clean prediction function (`predict`) that returns the class, confidence, and all class probabilities.

---

## ✨ Features

- Upload a flower image through the web interface (JPG, JPEG, PNG, BMP, WEBP).
- Preview the uploaded image.
- Predict the flower category with the trained CNN.
- Display the predicted class and a confidence metric.
- Show a table of probabilities for every class.
- Reusable model-loading and prediction helpers in `main.py`.
- Run the application locally using Streamlit.

---

## 🧰 Technologies Used

| Technology | Purpose |
| ---------- | ------- |
| Python | Main programming language |
| TensorFlow / Keras | Deep-learning model development and inference |
| NumPy | Numerical operations and array handling |
| Matplotlib | Data visualization (sample images, training curves) |
| Streamlit | Interactive web application |
| Pillow (PIL) | Image loading and handling |
| Pandas | Tabular display of class probabilities |
| Scikit-learn | Confusion matrix / classification metrics |
| Jupyter Notebook | Model development and experimentation |

Install everything with:

```bash
pip install tensorflow streamlit numpy matplotlib pillow pandas scikit-learn jupyter
```

---

## 🗂️ Dataset

The dataset is organized as **one folder per class** and loaded with `tf.keras.utils.image_dataset_from_directory`.

- **Dataset source:** [Kaggle – Flower Recognition dataset](https://www.kaggle.com/datasets/alxmamaev/flowers-recognition) (includes daisy, dandelion, rose, sunflower, tulip)
- **Number of flower categories:** 5
- **Flower categories:** `daisy`, `dandelion`, `rose`, `sunflower`, `tulip`
- **Total images:** 4,317
- **Image size used for training:** 128 × 128 (RGB)
- **Training / validation split:** 70% training (3,022 images) / 20% validation (863 images); the remaining 10% (1,295 images) is held out by the notebook for additional checks

> The folder names under `flowers/` are sorted alphabetically by the prediction helper, which gives the class-index mapping `0=daisy, 1=dandelion, 2=rose, 3=sunflower, 4=tulip` — the same order used by `image_dataset_from_directory`.

---

## 🧠 Model Development Workflow

1. **Data collection** – collect labelled images for the five flower categories.
2. **Data preparation** – organize images into class-wise folders under `flowers/`.
3. **Preprocessing** – resize every image to 128 × 128 and rescale pixel values to `[0, 1]` with a `Rescaling(1/255)` layer (applied identically at training and inference).
4. **Dataset splitting** – create training and validation datasets with `validation_split` and a fixed `seed`.
5. **Model training** – train the CNN with the Adam optimizer and early stopping.
6. **Model evaluation** – evaluate with accuracy/loss curves and a classification report.
7. **Model saving** – save the trained model to `Flower-Image_classfication.keras`.
8. **Streamlit integration** – load the saved model into the app with `st.cache_resource`.
9. **Prediction** – accept an uploaded image, preprocess it, and display the predicted class, confidence, and probabilities.

### Model Details

| Item | Project detail |
| ---- | -------------- |
| Model architecture | Custom CNN (3 Conv2D blocks + Dense classifier) |
| Input image dimensions | 128 × 128 × 3 (RGB) |
| Convolution blocks | Conv2D(32) → MaxPooling → Conv2D(64) → MaxPooling → Conv2D(128) → MaxPooling, all 3×3 ReLU with `same` padding |
| Classifier head | Flatten → Dense(128, ReLU) → Dropout(0.5) → Dense(5, Softmax) |
| Total parameters | 4,288,325 (≈16.36 MB) |
| Number of output classes | 5 |
| Optimizer | Adam (learning rate = 0.001) |
| Loss function | Sparse categorical cross-entropy |
| Epochs | 100 (with `EarlyStopping`, `patience=3`, restoring best weights) |

---

## 📊 Evaluation Results

Results observed during training in the notebook (best validation epoch reported before early stopping). Re-run the notebook to reproduce/verify these numbers on your machine.

| Metric | Result |
| ------ | ------ |
| Training accuracy | ≈ 98.6% (best epoch: 98.64%) |
| Validation accuracy | ≈ 91.8% (best epoch: 91.77%) |
| Training loss | ≈ 0.043 (best epoch: 0.0432) |
| Validation loss | ≈ 0.623 (best epoch: 0.6232) |
| Test / hold-out accuracy | Not evaluated separately in the current notebook |

> Accuracy and loss curves, confusion matrix, and classification-report utilities are included in the notebook for fuller evaluation.

---

## 🖥️ Application Preview

Add screenshots of your Streamlit application to the repository and update the image paths below.

![Application Home Page](screenshots/home.png)

![Flower Prediction Result](screenshots/prediction.png)

Suggested screenshot folder:

```
screenshots/
├── home.png
└── prediction.png
```

---

## 📁 Project Structure

```
Flower_Classification/
│
├── app.py                            # Streamlit application
├── main.py                           # Model loading + prediction helpers
├── Flower_Classification.ipynb       # Data exploration, training, evaluation
├── Flower-Image_classfication.keras  # Trained Keras model (≈51 MB)
├── README.md                         # Project documentation
├── flowers/                          # Dataset (one folder per class)
│   ├── daisy/
│   ├── dandelion/
│   ├── rose/
│   ├── sunflower/
│   └── tulip/
└── screenshots/                      # Application screenshots (optional)
```

---

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/rushita-koradiya/Flower_Classification.git
```

### 2. Open the project directory

```bash
cd Flower_Classification
```

### 3. Create a virtual environment (recommended)

Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

macOS / Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

### 4. Install dependencies

```bash
python -m pip install --upgrade pip
pip install tensorflow streamlit numpy matplotlib pillow pandas scikit-learn jupyter
```

> Make sure the trained model file `Flower-Image_classfication.keras` is present in the project root before running the app.

---

## 🚀 Run the Streamlit Application

From the project root directory:

```bash
streamlit run app.py
```

Streamlit will display a local URL in the terminal, usually:

```
http://localhost:8501
```

Open that address in your browser while the application is running.

The localhost address is available on the computer running Streamlit. It is not a public live-demo link. To share the application online, deploy it to a hosting service such as **Streamlit Community Cloud** and add the resulting public URL here.

**Public application URL:** _[Add your deployed Streamlit URL, once available]_

---

## 🧪 How to Use

1. Start the Streamlit application (`streamlit run app.py`).
2. Open the application in your browser.
3. Upload an image of a flower in a supported format (JPG, JPEG, PNG, BMP, WEBP).
4. Wait for the model to process the image.
5. View the predicted flower category, the confidence metric, and the per-class probability table.

For best results, use a clear image in which the flower is clearly visible. Predictions may be less reliable for blurry images, unusual lighting, or images outside the categories used during training.

### Use the model directly in Python

```python
from PIL import Image
from main import load_model, load_class_names, predict

model = load_model()
class_names = load_class_names()

image = Image.open("flowers/rose/sample.jpg")
predicted_class, confidence, probabilities = predict(image, model, class_names)

print(predicted_class, f"{confidence:.2%}")
print(probabilities)
```

### Train / explore the model

```bash
jupyter notebook Flower_Classification.ipynb
```

---

## 🔮 Future Improvements

- Add more flower categories and training images.
- Improve generalization with data augmentation and regularization.
- Compare different deep-learning architectures (e.g., transfer learning with MobileNetV2 / ResNet).
- Add a confusion matrix and class-wise precision/recall evaluation to the app.
- Deploy the application with a public URL.
- Improve the interface for mobile and desktop users.

---

## ⚠️ Limitations

- Predictions are limited to the five categories in the training dataset.
- Prediction quality depends on dataset size, image quality, and model performance.
- The model may give incorrect predictions for unclear images or images outside its trained categories.
- This project is intended for learning and demonstration purposes.

---

## 👩‍💻 Author

**Rushita Koradiya**

- GitHub: [rushita-koradiya](https://github.com/rushita-koradiya)
- Project repository: [Flower_Classification](https://github.com/rushita-koradiya/Flower_Classification)

---

## 📄 License

No particular open-source license is claimed here. Add a license to the repository if you intend to specify reuse and distribution permissions (e.g., MIT).

---

<p align="center">
  <b>🌸 Thank you for visiting the Flower Classification project!</b>
</p>
