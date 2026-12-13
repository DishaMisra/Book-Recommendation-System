
# Book Recommendation System

An end-to-end Book Recommendation System built using Python, Pandas, Scikit-learn, and Streamlit. It uses K-Nearest Neighbors (KNN) collaborative filtering to recommend similar books based on user ratings.

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- SciPy
- Streamlit
- Docker

## Project Workflow

- config.yaml
- entity
- config/configuration.py
- components
- pipeline
- main.py
- app.py

## Features

- Book recommendations using KNN.
- Collaborative filtering based on user ratings.
- Data preprocessing and cleaning.
- Interactive Streamlit web application.
- Modular project structure.

## How to Run the Project Locally

### Step 1: Clone the Repository

```bash
git clone <your-repository-url>
```

Navigate to the project folder:

```bash
cd Book-Recommendation-System
```

### Step 2: Create a Virtual Environment

```powershell
python -m venv .venv
```

### Step 3: Activate the Virtual Environment

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 4: Install Requirements

```bash
pip install -r requirements.txt
```

### Step 5: Run the Application

```bash
streamlit run app.py
```

Open the application in your browser:

http://localhost:8501

## Docker Deployment (Optional)

Build the Docker image:

```bash
docker build -t book-recommender .
```

Run the Docker container:

```bash
docker run -d -p 8501:8501 book-recommender
```

Access the application at:

http://localhost:8501

## Future Improvements

- Improve recommendation accuracy.
- Explore content-based filtering.
- Enhance the user interface.
- Deploy the application on a cloud platform.

## Author

Disha Misra
