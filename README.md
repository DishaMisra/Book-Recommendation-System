# Book Recommendation System

An end-to-end Book Recommendation System built using Python, Pandas, Scikit-learn, and Streamlit. The project uses K-Nearest Neighbors (KNN)-based collaborative filtering to recommend similar books based on user ratings.

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- SciPy
- Streamlit
- PyYAML
- Docker

## Project Workflow

The project follows a modular pipeline-based architecture:

1. **Configuration:** Manages project settings using `config.yaml`.
2. **Entity:** Defines configuration and artifact entities.
3. **Data Ingestion:** Loads the book and ratings datasets.
4. **Data Preprocessing:** Cleans and transforms the data for recommendation.
5. **Model Building:** Uses K-Nearest Neighbors (KNN) for collaborative filtering.
6. **Recommendation Pipeline:** Generates book recommendations based on user ratings.
7. **Streamlit Application:** Provides an interactive interface for users.

## Features

- Book recommendations using KNN.
- Collaborative filtering based on user ratings.
- Data preprocessing and cleaning.
- Interactive Streamlit web application.
- Modular and reusable project structure.

## Project Structure

```text
Book Recommendation/
│
├── books_recommender/
│   ├── components/
│   ├── config/
│   ├── entity/
│   ├── pipeline/
│   └── utils/
│
├── config/
├── artifacts/
├── notebook/
├── templates/
├── app.py
├── main.py
├── config.yaml
├── requirements.txt
├── setup.py
├── Dockerfile
└── README.md
```

## How to Run the Project Locally

### Step 1: Clone the Repository

```bash
git clone <your-repository-url>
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

### Step 4: Install Dependencies

```powershell
pip install -r requirements.txt
```

### Step 5: Run the Application

```powershell
streamlit run app.py
```

If Streamlit is not recognized in Windows PowerShell, use:

```powershell
python -m streamlit run app.py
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

## Application Preview

The application provides an interactive interface where users can select a book and receive five recommendations based on collaborative filtering.

![Book Recommendation System](screenshots/ss.png)

## Author

Disha Misra
