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
  <img src="https://img.shields.io/badge/Interface-Streamlit-FF4B4B?logo=streamlit&logoColor=white" alt="Streamlit">
</p>

## 📌 Project Overview

**Flower Classification** is a deep-learning project that identifies the category of a flower from an input image. The project uses an image-classification model to learn visual patterns from flower images and predict the most likely flower category for a new image.

A Streamlit interface makes the model accessible through a simple web application. Users can provide a flower image and view the model's prediction.

> **Note:** Update the dataset details, flower categories, model architecture, and evaluation scores below so they exactly match the implementation in this repository. Do not publish estimated results as measured results.

## 🎯 Project Objectives

- Build an image-classification model using deep learning.
- Prepare and preprocess flower images for model training.
- Train and evaluate a model to recognize flower categories.
- Load the trained model for prediction on new images.
- Create an interactive application using Streamlit.

## ✨ Features

- Upload a flower image through the web interface.
- Preview the selected image.
- Generate a flower-category prediction using the trained model.
- Display the prediction in a user-friendly interface.
- Run the application locally using Streamlit.

## 🧰 Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| TensorFlow / Keras* | Deep-learning model development and inference |
| NumPy | Numerical operations |
| Matplotlib* | Data visualization |
| Streamlit | Interactive web application |
| Pillow (PIL)* | Image loading and handling |
| Jupyter Notebook* | Model development and experimentation |

\*Keep only the libraries that are actually used in the project. Refer to `requirements.txt` for the installed package list.

## 🗂️ Dataset

The model is trained using a labelled flower-image dataset. Each image belongs to a flower category, and the model learns to distinguish categories from image features.

**Dataset information to complete:**

- Dataset source: `[Add dataset name and source link]`
- Number of flower categories: `[Add number]`
- Flower categories: `[List the exact class names used by the model]`
- Image size used for training: `[Add image height × width]`
- Training / validation / test split: `[Add actual split, if used]`

The folder names or class-index mapping used during training should be consistent with the class labels used during prediction.

## 🧠 Model Development Workflow

The overall workflow of the project is:

1. **Data collection** – collect labelled images for the flower categories.
2. **Data preparation** – organize images into the required class-wise folders.
3. **Preprocessing** – resize images to the model's expected dimensions and apply the same preprocessing during training and prediction.
4. **Dataset splitting** – separate training, validation, and test data where applicable.
5. **Model training** – train the selected deep-learning architecture on the training images.
6. **Model evaluation** – evaluate performance using the metrics calculated in the project.
7. **Model saving** – save the trained model for later use.
8. **Streamlit integration** – load the saved model into the application.
9. **Prediction** – accept an image, preprocess it, and display the predicted class.

### Model Details

| Item | Project detail |
|---|---|
| Model architecture | `[Enter actual architecture, e.g. custom CNN]` |
| Input image dimensions | `[Enter actual dimensions]` |
| Number of output classes | `[Enter actual number]` |
| Optimizer | `[Enter actual optimizer]` |
| Loss function | `[Enter actual loss function]` |
| Epochs | `[Enter actual number]` |

### Evaluation Results

Add the actual results from your model evaluation. Do not enter values unless they were measured during training or testing.

| Metric | Result |
|---|---:|
| Training accuracy | `[Add result]` |
| Validation accuracy | `[Add result]` |
| Test accuracy | `[Add result, if evaluated]` |
| Training loss | `[Add result]` |
| Validation loss | `[Add result]` |

## 🖥️ Application Preview

Add screenshots of your Streamlit application to the repository and update the image paths below.

```markdown
![Application Home Page](screenshots/home.png)
![Flower Prediction Result](screenshots/prediction.png)
```

Suggested screenshot folder:

```text
screenshots/
├── home.png
└── prediction.png
```

## 📁 Project Structure

The structure below is a suggested layout. Adjust the names to match the files and folders in your repository.

```text
Flower_Classification/
│
├── app.py                  # Streamlit application (if named app.py)
├── requirements.txt        # Project dependencies
├── README.md               # Project documentation
├── *.ipynb                 # Model training notebook(s)
├── model/                  # Saved model file(s), if included
├── dataset/                # Dataset, if included
└── screenshots/            # Application screenshots
```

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

**Windows:**

```bash
python -m venv venv
venv\Scripts\activate
```

**macOS / Linux:**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 4. Install dependencies

If your repository contains a `requirements.txt` file:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If it does not contain that file, install the packages listed in your project's actual imports and create a `requirements.txt` before sharing the project.

## 🚀 Run the Streamlit Application

From the project root directory, run the following command (assuming the application file is named `app.py`):

```bash
streamlit run app.py
```

Streamlit will display a local URL in the terminal, usually:

```text
http://localhost:8501
```

Open that address in your browser while the application is running.

> The localhost address is available on the computer running Streamlit. It is not a public live-demo link. To share the application online, deploy it to a hosting service such as Streamlit Community Cloud and add the resulting public URL here.

**Public application URL:** `[Add your deployed Streamlit URL, once available]`

## 🧪 How to Use

1. Start the Streamlit application.
2. Open the application in your browser.
3. Upload an image of a flower in a supported format.
4. Wait for the model to process the image.
5. View the predicted flower category and any additional output provided by the app.

For best results, use a clear image in which the flower is visible. Predictions may be less reliable for blurry images, unusual lighting, or images outside the categories used during training.

## 🔮 Future Improvements

- Add more flower categories and training images.
- Improve generalization with suitable data augmentation.
- Compare different deep-learning architectures.
- Display prediction confidence, if supported by the model.
- Add a confusion matrix and class-wise evaluation.
- Deploy the application with a public URL.
- Improve the interface for mobile and desktop users.

## ⚠️ Limitations

- Predictions are limited to the categories represented in the training dataset.
- Prediction quality depends on dataset size, image quality, and model performance.
- The model may give incorrect predictions for unclear images or images outside its trained categories.
- This project is intended for learning and demonstration purposes.

## 👩‍💻 Author

**Rushita Koradiya**

- GitHub: [rushita-koradiya](https://github.com/rushita-koradiya)
- Project repository: [Flower_Classification](https://github.com/rushita-koradiya/Flower_Classification)

## 📄 License

Add a license to the repository if you intend to specify reuse and distribution permissions. Until then, no particular open-source license is claimed here.

---

<p align="center">
  <b>🌸 Thank you for visiting the Flower Classification project!</b>
</p>
