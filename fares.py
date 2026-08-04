from fastapi import APIRouter
from database import get_connection
from psycopg2.extras import RealDictCursor
from logging_config import logger


router = APIRouter(
    prefix="/fares",
    tags=["Fares"]
)



@router.get("/")
def get_fares():

    connection = get_connection()

    cursor = connection.cursor(
        cursor_factory=RealDictCursor
    )


    cursor.execute(
        """
        SELECT *

        FROM v_route_fares

        ORDER BY origin, destination;
        """
    )


    data = cursor.fetchall()


    cursor.close()
    connection.close()


    logger.info(
        f"Returned {len(data)} fares"
    )


    return data

@router.get("/search")
def search_fare(
    origin:str,
    destination:str
):

    connection = get_connection()

    cursor = connection.cursor(
        cursor_factory=RealDictCursor
    )


    cursor.execute(
        """
        SELECT *

        FROM v_route_fares

        WHERE origin=%s

        AND destination=%s;
        """,

        (
            origin,
            destination
        )
    )


    result = cursor.fetchone()


    cursor.close()
    connection.close()


    return result