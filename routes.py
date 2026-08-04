from fastapi import APIRouter
from database import get_connection
from psycopg2.extras import RealDictCursor
from logging_config import logger


router = APIRouter(
    prefix="/routes",
    tags=["Routes"]
)


@router.get("/")
def get_routes():

    logger.info("Fetching taxi routes")

    connection = get_connection()

    cursor = connection.cursor(
        cursor_factory=RealDictCursor
    )


    try:

        cursor.execute(
            """
            SELECT
                r.id,
                o.name AS origin,
                d.name AS destination,
                r.distance_km,
                a.name AS association

            FROM routes r

            JOIN locations o
            ON o.id = r.origin_id

            JOIN locations d
            ON d.id = r.destination_id

            LEFT JOIN associations a
            ON a.id = r.association_id

            WHERE r.is_active = TRUE

            ORDER BY origin, destination;
            """
        )


        return cursor.fetchall()


    finally:

        cursor.close()
        connection.close()