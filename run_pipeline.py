from logging_config import logger

from extract import extract_all
from transform import transform_all
from validate import validate_all
from load import load_all



"""
Vaal Taxi Fare API
ETL Pipeline Runner

Pipeline:

PostgreSQL
    |
    |
Extract
    |
    |
Transform
    |
    |
Validate
    |
    |
Load
    |
    |
PostgreSQL


"""


def run_pipeline():

    try:

        logger.info(
            "=============================="
        )

        logger.info(
            "Starting Vaal Taxi ETL Pipeline"
        )

        logger.info(
            "=============================="
        )


        # Step 1
        # Extract data from taxi_db

        extracted_data = extract_all()



        # Step 2
        # Clean and transform data

        transformed_data = transform_all(
            extracted_data
        )



        # Step 3
        # Validate transformed data

        validated_data = validate_all(
            transformed_data
        )



        # Step 4
        # Load data back into database

        load_all(
            validated_data
        )



        logger.info(
            "=============================="
        )

        logger.info(
            "ETL Pipeline completed successfully"
        )

        logger.info(
            "=============================="
        )



    except Exception as error:


        logger.error(
            f"ETL Pipeline failed: {error}"
        )


        raise




if __name__ == "__main__":

    run_pipeline()