
import os
import sys
import pickle
import pandas as pd

from books_recommender.logger.log import logging
from books_recommender.config.configuration import AppConfiguration
from books_recommender.exception.exception_handler import AppException


class DataValidation:

    def __init__(self, app_config=AppConfiguration()):
        try:
            self.data_validation_config = app_config.get_data_validation_config()

        except Exception as e:
            raise AppException(e, sys) from e

    def preprocess_data(self):
        try:
            logging.info("Starting data preprocessing and validation.")

            # Reading ratings and books datasets
            ratings = pd.read_csv(
                self.data_validation_config.ratings_csv_file,
                sep=";",
                on_bad_lines="skip",
                encoding="latin-1"
            )

            books = pd.read_csv(
                self.data_validation_config.books_csv_file,
                sep=";",
                on_bad_lines="skip",
                encoding="latin-1"
            )

            logging.info(f"Shape of ratings data file: {ratings.shape}")
            logging.info(f"Shape of books data file: {books.shape}")

            # Validating required columns
            if not all(col in books.columns for col in [
                'ISBN', 'Book-Title', 'Book-Author',
                'Year-Of-Publication', 'Publisher', 'Image-URL-L'
            ]):
                raise ValueError("Required columns are missing from books dataset.")

            if not all(col in ratings.columns for col in [
                'User-ID', 'ISBN', 'Book-Rating'
            ]):
                raise ValueError("Required columns are missing from ratings dataset.")

            # Selecting required columns from books dataset
            # Image URL is retained for displaying book posters
            books = books[
                [
                    'ISBN',
                    'Book-Title',
                    'Book-Author',
                    'Year-Of-Publication',
                    'Publisher',
                    'Image-URL-L'
                ]
            ]

            # Renaming books dataset columns
            books.rename(
                columns={
                    "Book-Title": 'title',
                    'Book-Author': 'author',
                    "Year-Of-Publication": 'year',
                    "Publisher": 'publisher',
                    "Image-URL-L": 'image_url'
                },
                inplace=True
            )

            # Renaming ratings dataset columns
            ratings.rename(
                columns={
                    "User-ID": 'user_id',
                    'Book-Rating': 'rating'
                },
                inplace=True
            )

            # Selecting users who have rated more than 200 books
            x = ratings['user_id'].value_counts() > 200
            y = x[x].index

            ratings = ratings[ratings['user_id'].isin(y)]

            logging.info(
                f"Ratings data shape after user filtering: {ratings.shape}"
            )

            # Merging ratings and books datasets
            ratings_with_books = ratings.merge(
                books,
                on='ISBN',
                how='inner'
            )

            logging.info(
                f"Shape of merged ratings and books data: {ratings_with_books.shape}"
            )

            # Calculating the number of ratings for each book
            number_rating = (
                ratings_with_books.groupby('title')['rating']
                .count()
                .reset_index()
            )

            number_rating.rename(
                columns={'rating': 'num_of_rating'},
                inplace=True
            )

            # Merging book rating counts with the main dataset
            final_rating = ratings_with_books.merge(
                number_rating,
                on='title',
                how='inner'
            )

            # Retaining books with at least 50 ratings
            final_rating = final_rating[
                final_rating['num_of_rating'] >= 50
            ]

            # Removing duplicate user-book ratings
            final_rating.drop_duplicates(
                ['user_id', 'title'],
                inplace=True
            )

            logging.info(
                f"Shape of the final clean dataset: {final_rating.shape}"
            )

            if final_rating.empty:
                raise ValueError(
                    "Final cleaned dataset is empty. "
                    "Check the filtering conditions and input data."
                )

            # Saving cleaned data for the transformation stage
            os.makedirs(
                self.data_validation_config.clean_data_dir,
                exist_ok=True
            )

            final_rating.to_csv(
                os.path.join(
                    self.data_validation_config.clean_data_dir,
                    'clean_data.csv'
                ),
                index=False
            )

            logging.info(
                f"Cleaned data successfully saved to: "
                f"{self.data_validation_config.clean_data_dir}"
            )

            # Saving final_rating object for the web application
            os.makedirs(
                self.data_validation_config.serialized_objects_dir,
                exist_ok=True
            )

            with open(
                os.path.join(
                    self.data_validation_config.serialized_objects_dir,
                    "final_rating.pkl"
                ),
                'wb'
            ) as file:
                pickle.dump(final_rating, file)

            logging.info(
                f"Final rating serialized object successfully saved to: "
                f"{self.data_validation_config.serialized_objects_dir}"
            )

            logging.info("Data preprocessing and validation completed successfully.")

        except Exception as e:
            logging.exception("Error occurred during data preprocessing and validation.")
            raise AppException(e, sys) from e

    def initiate_data_validation(self):
        try:
            logging.info(
                f"{'=' * 20} Data Validation Started {'=' * 20}"
            )

            self.preprocess_data()

            logging.info(
                f"{'=' * 20} Data Validation Completed {'=' * 20}\n\n"
            )

        except Exception as e:
            logging.exception("Data Validation stage failed.")
            raise AppException(e, sys) from e
