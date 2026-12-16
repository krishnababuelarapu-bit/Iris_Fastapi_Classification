# 🌸 Iris Flower Classification using Machine Learning & FastAPI

## 📌 Project Overview

This project implements a Machine Learning classification model to predict the species of an Iris flower based on its sepal length, sepal width, petal length, and petal width.

The model is developed using **Logistic Regression** from Scikit-learn and deployed using **FastAPI** to provide predictions through REST API endpoints.

## 🎯 Project Objectives

- Understand the Machine Learning classification process.
- Perform data preprocessing and feature scaling.
- Train a Logistic Regression classification model.
- Evaluate model performance using accuracy score.
- Save the trained model using Joblib.
- Deploy the ML model using FastAPI.
- Generate predictions through API requests.

## 🛠️ Technologies Used

- Python
- NumPy
- Pandas
- Scikit-learn
- FastAPI
- Uvicorn
- Pydantic
- Joblib

## 📊 Dataset Information

The project uses the built-in Iris dataset available in Scikit-learn.

The dataset contains 150 samples belonging to three Iris flower species.

### Input Features

| Feature | Description |
|---|---|
| Sepal Length | Length of the sepal |
| Sepal Width | Width of the sepal |
| Petal Length | Length of the petal |
| Petal Width | Width of the petal |

### Target Classes

1. Setosa
2. Versicolor
3. Virginica

## ⚙️ Machine Learning Workflow

1. Load the Iris dataset.
2. Split the dataset into training and testing sets.
3. Apply StandardScaler for feature scaling.
4. Build a Pipeline using StandardScaler and Logistic Regression.
5. Train the classification model.
6. Evaluate the model using Accuracy Score.
7. Save the trained model using Joblib.
8. Load the model into FastAPI.
9. Accept user input and return flower species predictions.

## 🚀 Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Folder

```bash
cd iris-classification-fastapi
```

### 3. Create a Virtual Environment

```bash
python -m venv myenv
```

### 4. Activate Virtual Environment

Windows PowerShell:

```powershell
.\myenv\Scripts\Activate.ps1
```

### 5. Install Required Libraries

```bash
pip install scikit-learn fastapi uvicorn numpy pandas pydantic joblib
```

## ▶️ Running the Application

Start the FastAPI server using:

```bash
uvicorn main:app --reload
```

Open your browser and visit:

**API Documentation (Swagger UI):**

```text
http://127.0.0.1:8000/docs
```

## 🔮 Sample Prediction Input

```json
{
    "sepal_length": 5.1,
    "sepal_width": 3.5,
    "petal_length": 1.4,
    "petal_width": 0.2
}
```

Expected predicted species: `Setosa`

*The exact API request format depends on your FastAPI implementation.*

## 📈 Model Evaluation

The model performance is evaluated using the Accuracy Score metric.

```python
accuracy_score(y_test, y_pred)
```

## 📂 Project Structure

```text
iris-classification-fastapi/
│
├── main.py
├── model.py
├── iris_model.pkl
├── requirements.txt
├── README.md
└── myenv/
```

*Note: Update the project structure according to your actual files. Do not upload your virtual environment to GitHub.*

## 💡 Future Improvements

- Add more classification algorithms.
- Improve model performance.
- Add input validation and error handling.
- Deploy the FastAPI application online.
- Build a simple frontend for user interaction.

## 👨‍💻 Author

**Elarapu Krishna Babu**

GitHub: https://github.com/krishnababuelarapu-bit

---

⭐ If you find this project useful, consider giving it a star!
