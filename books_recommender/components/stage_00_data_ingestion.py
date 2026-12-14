
import os
import sys
from six.moves import urllib
from urllib.parse import urlparse
import zipfile

from books_recommender.logger.log import logging
from books_recommender.exception.exception_handler import AppException
from books_recommender.config.configuration import AppConfiguration


class DataIngestion:

    def __init__(self, app_config=AppConfiguration()):
        """
        DataIngestion Initialization.
        data_ingestion_config: DataIngestionConfig
        """
        try:
            logging.info(
                f"{'=' * 20} Data Ingestion Started {'=' * 20}"
            )

            self.data_ingestion_config = app_config.get_data_ingestion_config()

        except Exception as e:
            logging.exception("Data Ingestion initialization failed.")
            raise AppException(e, sys) from e

    def download_data(self):
        """
        Fetch the dataset from the configured URL.
        Returns the downloaded ZIP file path.
        """
        try:
            dataset_url = self.data_ingestion_config.dataset_download_url
            zip_download_dir = self.data_ingestion_config.raw_data_dir

            # Creating raw data directory
            os.makedirs(zip_download_dir, exist_ok=True)

            # Extracting filename from URL
            data_file_name = os.path.basename(
                urlparse(dataset_url).path
            )

            if not data_file_name:
                data_file_name = "books_data.zip"

            zip_file_path = os.path.join(
                zip_download_dir,
                data_file_name
            )

            logging.info(
                f"Downloading dataset from {dataset_url}"
            )

            logging.info(
                f"Download destination: {zip_file_path}"
            )

            # Downloading dataset
            urllib.request.urlretrieve(
                dataset_url,
                zip_file_path
            )

            if not os.path.isfile(zip_file_path):
                raise FileNotFoundError(
                    f"Downloaded ZIP file not found: {zip_file_path}"
                )

            logging.info(
                f"Dataset downloaded successfully: {zip_file_path}"
            )

            return zip_file_path

        except Exception as e:
            logging.exception("Dataset download failed.")
            raise AppException(e, sys) from e

    def extract_zip_file(self, zip_file_path: str):
        """
        Extracts the downloaded ZIP file into the ingested directory.
        """
        try:
            ingested_dir = self.data_ingestion_config.ingested_dir

            # Creating ingestion directory
            os.makedirs(ingested_dir, exist_ok=True)

            # Validating ZIP file
            if not zipfile.is_zipfile(zip_file_path):
                raise ValueError(
                    f"Invalid ZIP file: {zip_file_path}"
                )

            # Extracting dataset
            with zipfile.ZipFile(zip_file_path, 'r') as zip_ref:
                zip_ref.extractall(ingested_dir)

            logging.info(
                f"Dataset extracted successfully into: {ingested_dir}"
            )

        except Exception as e:
            logging.exception("ZIP extraction failed.")
            raise AppException(e, sys) from e

    def initiate_data_ingestion(self):
        try:
            logging.info(
                f"{'=' * 20} Data Ingestion Started {'=' * 20}"
            )

            zip_file_path = self.download_data()

            self.extract_zip_file(
                zip_file_path=zip_file_path
            )

            logging.info(
                f"{'=' * 20} Data Ingestion Completed {'=' * 20}\n\n"
            )

        except Exception as e:
            logging.exception("Data Ingestion stage failed.")
            raise AppException(e, sys) from e
