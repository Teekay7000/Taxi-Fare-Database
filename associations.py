from fastapi import APIRouter
from database import get_connection
from psycopg2.extras import RealDictCursor


router = APIRouter(
    prefix="/associations",
    tags=["Associations"]
)



@router.get("/")
def get_associations():

    connection=get_connection()

    cursor=connection.cursor(
        cursor_factory=RealDictCursor
    )


    cursor.execute(
        """
        SELECT *

        FROM associations

        ORDER BY name;
        """
    )


    data=cursor.fetchall()


    cursor.close()
    connection.close()


    return data