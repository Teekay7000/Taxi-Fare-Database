import sys
import os

sys.path.append(
    os.path.dirname(
        os.path.dirname(
            os.path.dirname(
                os.path.abspath(__file__)
            )
        )
    )
)


from database import (
    get_connection,
    save_pipeline_run
)
from logging_config import logger



def check_database_connection():

    try:

        conn = get_connection()

        conn.close()

        logger.info(
            "Database connection OK"
        )

        return True


    except Exception as error:

        logger.error(
            f"Database connection failed: {error}"
        )

        return False



def check_table_counts():


    conn = get_connection()

    cursor = conn.cursor()


    tables = [

        "locations",
        "routes",
        "fares",
        "fare_history",
        "associations",
        "data_sources"

    ]


    results = {}


    for table in tables:


        cursor.execute(

            f"""
            SELECT COUNT(*)
            FROM {table};
            """

        )


        count = cursor.fetchone()[0]


        results[table] = count


        logger.info(
            f"{table}: {count} records"
        )


    cursor.close()

    conn.close()


    return results



def check_missing_fares():


    conn = get_connection()

    cursor = conn.cursor()


    cursor.execute(

        """

        SELECT COUNT(*)

        FROM routes r

        LEFT JOIN fares f

        ON r.id=f.route_id

        WHERE f.id IS NULL;


        """

    )


    missing = cursor.fetchone()[0]


    cursor.close()

    conn.close()



    if missing > 0:

        logger.warning(

            f"{missing} routes have no fares"

        )


    else:

        logger.info(
            "All routes have fares"
        )


    return missing


def run_health_check():

    logger.info(
        "Starting database health check"
    )


    try:

        check_database_connection()

        counts = check_table_counts()

        check_missing_fares()


        total_records = sum(
            counts.values()
        )


        save_pipeline_run(
            process_name="Database Health Check",
            status="SUCCESS",
            records_processed=total_records
        )


        logger.info(
            "Database health check completed"
        )


    except Exception as error:


        save_pipeline_run(
            process_name="Database Health Check",
            status="FAILED",
            error_message=str(error)
        )


        logger.error(
            f"Health check failed: {error}"
        )


        raise


if __name__ == "__main__":

    run_health_check()