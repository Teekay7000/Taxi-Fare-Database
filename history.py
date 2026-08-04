from fastapi import APIRouter
from database import get_connection
from psycopg2.extras import RealDictCursor


router = APIRouter(
    prefix="/history",
    tags=["Fare History"]
)



@router.get("/{route_id}")
def fare_history(route_id:int):

    connection=get_connection()


    cursor=connection.cursor(
        cursor_factory=RealDictCursor
    )


    cursor.execute(
        """
        SELECT

        old_fare,
        new_fare,
        increase_amount,
        increase_percentage,
        effective_date,
        notes


        FROM fare_history


        WHERE route_id=%s


        ORDER BY effective_date DESC;

        """,

        (route_id,)
    )


    result=cursor.fetchall()


    cursor.close()
    connection.close()


    return result