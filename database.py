import psycopg2

from config import DATABASE_CONFIG
from logging_config import logger



def get_connection():

    try:

        connection = psycopg2.connect(
            **DATABASE_CONFIG
        )


        logger.info(
            "PostgreSQL connection successful"
        )


        return connection


    except Exception as error:

        logger.error(
            f"Database connection failed: {error}"
        )

        raise

def save_pipeline_run(
    process_name,
    status,
    records_processed=0,
    error_message=None,
    started_at=None,
    finished_at=None
):

    connection = get_connection()

    cursor = connection.cursor()


    cursor.execute(
        """
        INSERT INTO pipeline_runs
        (
            process_name,
            status,
            records_processed,
            error_message,
            started_at,
            finished_at
        )

        VALUES
        (
            %s,
            %s,
            %s,
            %s,
            COALESCE(%s, NOW()),
            COALESCE(%s, NOW())
        );

        """,
        (
            process_name,
            status,
            records_processed,
            error_message,
            started_at,
            finished_at
        )
    )


    connection.commit()

    cursor.close()

    connection.close()