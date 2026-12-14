# Book Recommendation System

An end-to-end Book Recommendation System built using Python, Pandas, NumPy, Scikit-learn, and Streamlit. The project uses **K-Nearest Neighbors (KNN)-based collaborative filtering** to identify similar books based on user rating patterns and recommend the top 5 books.

## Workflow

The project follows a modular, pipeline-based architecture:

1. **Configuration:** Manages project settings through `config/config.yaml`.
2. **Entity:** Defines configuration and artifact entities.
3. **Data Ingestion:** Loads the book and ratings datasets.
4. **Data Validation:** Validates the ingested data.
5. **Data Transformation:** Cleans and transforms the data for recommendation.
6. **Model Training:** Trains a KNN model using collaborative filtering.
7. **Recommendation:** Identifies similar books based on user rating patterns.
8. **Streamlit Application:** Provides an interactive interface for book recommendations.

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- SciPy
- Streamlit
- PyYAML
- Pickle
- Docker

## Features

- KNN-based book recommendations.
- Collaborative filtering using user rating patterns.
- Data preprocessing and validation.
- Model training and serialization.
- Interactive Streamlit web application.
- Top 5 similar book recommendations.
- Modular and reusable project structure.

## Project Structure

```text
Book-Recommendation-System/
│
├── artifacts/
│
├── books_recommender/
│   ├── components/
│   │   ├── stage_00_data_ingestion.py
│   │   ├── stage_01_data_validation.py
│   │   ├── stage_02_data_transformation.py
│   │   └── stage_03_model_trainer.py
│   │
│   ├── config/
│   ├── constant/
│   ├── entity/
│   ├── exception/
│   ├── logger/
│   ├── pipeline/
│   └── utils/
│
├── config/
│   └── config.yaml
│
├── logs/
├── notebook/
├── templates/
│   └── book_names.pkl
│
├── app.py
├── main.py
├── template.py
├── requirements.txt
├── setup.py
├── Dockerfile
├── .dockerignore
├── .gitignore
├── LICENSE
└── README.md
```

## How to Run the Project Locally

The project was developed using **Visual Studio Code (VS Code)** with a Python virtual environment.

### Step 01 - Clone the Repository

Open the VS Code terminal and run:

```bash
git clone <your-repository-url>
```

Navigate to the project directory:

```bash
cd Book-Recommendation-System
```

### Step 02 - Create a Virtual Environment

```powershell
python -m venv .venv
```

### Step 03 - Activate the Virtual Environment

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 04 - Install the Requirements

```powershell
python -m pip install -r requirements.txt
```

### Step 05 - Run the Application

Start the Streamlit application:

```powershell
streamlit run app.py
```

Alternatively, use:

```powershell
python -m streamlit run app.py
```

Open the application in your browser:

`http://localhost:8501`

## Model Training

To train the recommendation model, run the training pipeline through:

```powershell
python main.py
```

Alternatively, use the **Train Recommender System** button in the Streamlit application if the training pipeline is configured.

## Docker Deployment

Docker deployment can be configured using the provided Dockerfile.

### Build the Docker Image

```bash
docker build -t book-recommender .
```

### Run the Docker Container

```bash
docker run -d -p 8501:8501 book-recommender
```

Access the application at:

`http://localhost:8501`

*Note: Docker deployment requires a configured Dockerfile and all required application dependencies and model artifacts.*

## Future Improvements

- Explore content-based filtering.
- Improve recommendation accuracy.
- Enhance the user interface.
- Deploy the application on AWS or other cloud platforms.

## Application Preview

The Streamlit application allows users to select a book and discover five similar recommendations through collaborative filtering.

![Book Recommendation System](screenshots/ss.png)

## Author

**Disha Misra**