import os
import sys
import pickle
import streamlit as st
import numpy as np
from books_recommender.logger.log import logging
from books_recommender.config.configuration import AppConfiguration
from books_recommender.pipeline.training_pipeline import TrainingPipeline
from books_recommender.exception.exception_handler import AppException

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="InkScribe Library",
    page_icon="📚",
    layout="wide"
)

# ---------------- CUSTOM BACKGROUND ----------------

st.markdown("""
<style>

/* Starry black background with blue particles */

.stApp {
    background-color: #03090e;

    background-image:
        radial-gradient(2px 2px at 20px 30px, #526b7c, transparent),
        radial-gradient(1px 1px at 80px 70px, #71899a, transparent),
        radial-gradient(2px 2px at 150px 120px, #344e61, transparent),
        radial-gradient(1px 1px at 220px 40px, #8299a9, transparent),
        radial-gradient(2px 2px at 280px 180px, #40596d, transparent),
        radial-gradient(1px 1px at 350px 90px, #617d91, transparent),
        radial-gradient(2px 2px at 420px 210px, #354e61, transparent);

    background-size: 500px 250px;
    background-repeat: repeat;
    background-attachment: fixed;
}

/* Main content */
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1400px;
}

/* Headings */
h1, h2, h3 {
    color: #ffffff !important;
}

/* Normal text */
p, label {
    color: #eeeeee !important;
}

/* Dropdown */
.stSelectbox div[data-baseweb="select"] {
    background-color: #202a34;
    border-radius: 8px;
}

/* Buttons */
.stButton button {
    background-color: #263b50;
    color: white;
    border: 1px solid #526b7c;
    border-radius: 8px;
}

.stButton button:hover {
    background-color: #38536d;
    color: white;
}

/* Book images */
.stImage img {
    border-radius: 8px;
}

/* Header */
header[data-testid="stHeader"] {
    background: transparent;
}

</style>
""", unsafe_allow_html=True)



class Recommendation:
    def __init__(self,app_config = AppConfiguration()):
        try:
            self.recommendation_config= app_config.get_recommendation_config()
        except Exception as e:
            raise AppException(e, sys) from e
        
    

    def fetch_poster(self,suggestion):
        try:
            book_name = []
            ids_index = []
            poster_url = []
            book_pivot =  pickle.load(open(self.recommendation_config.book_pivot_serialized_objects,'rb'))
            final_rating =  pickle.load(open(self.recommendation_config.final_rating_serialized_objects,'rb'))

            for book_id in suggestion:
                book_name.append(book_pivot.index[book_id])

            for name in book_name[0]: 
                ids = np.where(final_rating['title'] == name)[0][0]
                ids_index.append(ids)

            for idx in ids_index:
                url = final_rating.iloc[idx]['image_url']
                poster_url.append(url)

            return poster_url
        
        except Exception as e:
            raise AppException(e, sys) from e
        

    
    def recommend_book(self,book_name):
        try:
            books_list = []
            model = pickle.load(open(self.recommendation_config.trained_model_path,'rb'))
            book_pivot =  pickle.load(open(self.recommendation_config.book_pivot_serialized_objects,'rb'))
            book_id = np.where(book_pivot.index == book_name)[0][0]
            distance, suggestion = model.kneighbors(book_pivot.iloc[book_id,:].values.reshape(1,-1), n_neighbors=6 )

            poster_url = self.fetch_poster(suggestion)
            
            for i in range(len(suggestion)):
                    books = book_pivot.index[suggestion[i]]
                    for j in books:
                        books_list.append(j)
            return books_list , poster_url   
        
        except Exception as e:
            raise AppException(e, sys) from e
        

    
    def train_engine(self):
        try:
            obj = TrainingPipeline()
            obj.start_training_pipeline()
            st.text("Training Completed!")
            logging.info(f"Recommended successfully!")
        except Exception as e:
            raise AppException(e, sys) from e
        
    

    def recommendations_engine(self,selected_books):
        try:
            recommended_books,poster_url = self.recommend_book(selected_books)
            col1, col2, col3, col4, col5 = st.columns(5)
            with col1:
                st.text(recommended_books[1])
                st.image(poster_url[1])
            with col2:
                st.text(recommended_books[2])
                st.image(poster_url[2])

            with col3:
                st.text(recommended_books[3])
                st.image(poster_url[3])
            with col4:
                st.text(recommended_books[4])
                st.image(poster_url[4])
            with col5:
                st.text(recommended_books[5])
                st.image(poster_url[5])
        except Exception as e:
            raise AppException(e, sys) from e



if __name__ == "__main__":
    st.header('End to End Books Recommender System')
    st.text("This is a collaborative filtering based recommendation system!")

    obj = Recommendation()

    #Training
    if st.button('Train Recommender System'):
        obj.train_engine()

    book_names = pickle.load(open(os.path.join('templates','book_names.pkl') ,'rb'))
    selected_books = st.selectbox(
        "Type or select a book from the dropdown",
        book_names)
    
    #recommendation
    if st.button('Show Recommendation'):
        obj.recommendations_engine(selected_books)