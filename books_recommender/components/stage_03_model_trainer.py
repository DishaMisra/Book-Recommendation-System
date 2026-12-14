
import os
import sys
import pickle

from sklearn.neighbors import NearestNeighbors
from scipy.sparse import csr_matrix

from books_recommender.logger.log import logging
from books_recommender.config.configuration import AppConfiguration
from books_recommender.exception.exception_handler import AppException


class ModelTrainer:

    def __init__(self, app_config=AppConfiguration()):
        try:
            self.model_trainer_config = app_config.get_model_trainer_config()

        except Exception as e:
            raise AppException(e, sys) from e

    def train(self):
        try:
            logging.info("Starting model training.")

            # Loading transformed pivot data
            if not os.path.isfile(
                self.model_trainer_config.transformed_data_file_dir
            ):
                raise FileNotFoundError(
                    f"Transformed data file not found at: "
                    f"{self.model_trainer_config.transformed_data_file_dir}"
                )

            with open(
                self.model_trainer_config.transformed_data_file_dir,
                'rb'
            ) as file:
                book_pivot = pickle.load(file)

            logging.info(
                f"Loaded transformed pivot data with shape: {book_pivot.shape}"
            )

            # Checking transformed data
            if book_pivot.empty:
                raise ValueError(
                    "Transformed pivot dataset is empty."
                )

            # Converting pivot table into sparse matrix
            book_sparse = csr_matrix(book_pivot)

            logging.info(
                f"Sparse matrix created with shape: {book_sparse.shape}"
            )

            # Initializing KNN model
            model = NearestNeighbors(
                algorithm='brute',
                metric='cosine'
            )

            # Training model
            model.fit(book_sparse)

            logging.info(
                "KNN model training completed successfully."
            )

            # Saving trained model
            os.makedirs(
                self.model_trainer_config.trained_model_dir,
                exist_ok=True
            )

            file_name = os.path.join(
                self.model_trainer_config.trained_model_dir,
                self.model_trainer_config.trained_model_name
            )

            with open(file_name, 'wb') as file:
                pickle.dump(model, file)

            logging.info(
                f"Trained model successfully saved to: {file_name}"
            )

            logging.info("Model training stage completed successfully.")

        except Exception as e:
            logging.exception(
                "Error occurred during model training."
            )
            raise AppException(e, sys) from e

    def initiate_model_trainer(self):
        try:
            logging.info(
                f"{'=' * 20} Model Trainer Started {'=' * 20}"
            )

            self.train()

            logging.info(
                f"{'=' * 20} Model Trainer Completed {'=' * 20}\n\n"
            )

        except Exception as e:
            logging.exception("Model Trainer stage failed.")
            raise AppException(e, sys) from e
