import sys
import os
import time
import schedule


sys.path.append(
    os.path.dirname(
        os.path.dirname(
            os.path.dirname(
                os.path.abspath(__file__)
            )
        )
    )
)


from logging_config import logger
from health_check import run_health_check



"""
Vaal Taxi Fare API
Database Monitoring Scheduler

Purpose:
Automatically run database health checks
at scheduled times.
"""


def scheduled_health_check():

    logger.info(
        "Scheduled database check started"
    )


    try:

        run_health_check()


        logger.info(
            "Scheduled database check completed successfully"
        )


    except Exception as error:


        logger.error(
            f"Scheduled health check failed: {error}"
        )



# =====================================================
# Schedule Configuration
# =====================================================

# Run every day at 02:00

schedule.every().day.at(
    "02:00"
).do(
    scheduled_health_check
)



# Testing: run every minute
schedule.every(1).minutes.do(
    scheduled_health_check
)



logger.info(
    "Database monitoring scheduler is running..."
)



# Keep scheduler alive

while True:


    schedule.run_pending()


    time.sleep(60)