
import os
import sys
import pickle
import pandas as pd

from books_recommender.logger.log import logging
from books_recommender.config.configuration import AppConfiguration
from books_recommender.exception.exception_handler import AppException


class DataTransformation:

    def __init__(self, app_config=AppConfiguration()):
        try:
            self.data_transformation_config = app_config.get_data_transformation_config()
            self.data_validation_config = app_config.get_data_validation_config()

        except Exception as e:
            raise AppException(e, sys) from e

    def get_data_transformer(self):
        try:
            logging.info("Starting data transformation.")

            # Checking whether the cleaned dataset exists
            if not os.path.isfile(
                self.data_transformation_config.clean_data_file_path
            ):
                raise FileNotFoundError(
                    f"Clean data file not found at: "
                    f"{self.data_transformation_config.clean_data_file_path}"
                )

            # Loading cleaned dataset
            df = pd.read_csv(
                self.data_transformation_config.clean_data_file_path
            )

            logging.info(f"Shape of input clean dataset: {df.shape}")

            # Checking whether dataset is empty
            if df.empty:
                raise ValueError(
                    "The input clean dataset is empty."
                )

            # Validating required columns
            required_columns = ['user_id', 'title', 'rating']

            if not all(col in df.columns for col in required_columns):
                raise ValueError(
                    f"Required columns are missing. Expected: {required_columns}"
                )

            # Creating pivot table
            book_pivot = df.pivot_table(
                columns='user_id',
                index='title',
                values='rating'
            )

            logging.info(
                f"Shape of book pivot table: {book_pivot.shape}"
            )

            # Checking pivot table
            if book_pivot.empty:
                raise ValueError(
                    "Book pivot table is empty. Check the input dataset."
                )

            # Filling missing values
            book_pivot.fillna(0, inplace=True)

            # Saving transformed pivot table data
            os.makedirs(
                self.data_transformation_config.transformed_data_dir,
                exist_ok=True
            )

            with open(
                os.path.join(
                    self.data_transformation_config.transformed_data_dir,
                    "transformed_data.pkl"
                ),
                'wb'
            ) as file:
                pickle.dump(book_pivot, file)

            logging.info(
                f"Transformed pivot table saved successfully to: "
                f"{self.data_transformation_config.transformed_data_dir}"
            )

            # Keeping books name
            book_names = book_pivot.index

            # Creating serialized objects directory
            os.makedirs(
                self.data_validation_config.serialized_objects_dir,
                exist_ok=True
            )

            # Saving book_names objects for web application
            with open(
                os.path.join(
                    self.data_validation_config.serialized_objects_dir,
                    "book_names.pkl"
                ),
                'wb'
            ) as file:
                pickle.dump(book_names, file)

            logging.info(
                f"Book names serialization object saved to: "
                f"{self.data_validation_config.serialized_objects_dir}"
            )

            # Saving book_pivot objects for web application
            with open(
                os.path.join(
                    self.data_validation_config.serialized_objects_dir,
                    "book_pivot.pkl"
                ),
                'wb'
            ) as file:
                pickle.dump(book_pivot, file)

            logging.info(
                f"Book pivot serialization object saved to: "
                f"{self.data_validation_config.serialized_objects_dir}"
            )

            logging.info(
                "Data transformation completed successfully."
            )

        except Exception as e:
            logging.exception(
                "Error occurred during data transformation."
            )
            raise AppException(e, sys) from e

    def initiate_data_transformation(self):
        try:
            logging.info(
                f"{'=' * 20} Data Transformation Started {'=' * 20}"
            )

            self.get_data_transformer()

            logging.info(
                f"{'=' * 20} Data Transformation Completed {'=' * 20}\n\n"
            )

        except Exception as e:
            logging.exception(
                "Data Transformation stage failed."
            )
            raise AppException(e, sys) from e
