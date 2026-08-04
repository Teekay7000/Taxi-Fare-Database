from fastapi import APIRouter
from database import get_connection
from psycopg2.extras import RealDictCursor
from logging_config import logger


router = APIRouter(
    prefix="/locations",
    tags=["Locations"]
)


@router.get("/")
def get_locations():

    logger.info("Fetching all locations")

    connection = get_connection()

    cursor = connection.cursor(
        cursor_factory=RealDictCursor
    )

    try:

        cursor.execute(
            """
            SELECT
                id,
                name,
                latitude,
                longitude,
                area_type
            FROM locations
            ORDER BY name;
            """
        )

        locations = cursor.fetchall()


        logger.info(
            f"Returned {len(locations)} locations"
        )


        return locations


    except Exception as error:

        logger.error(
            f"Failed fetching locations: {error}"
        )

        return {
            "error": "Unable to fetch locations"
        }


    finally:

        cursor.close()
        connection.close()