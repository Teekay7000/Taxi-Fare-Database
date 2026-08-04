from database import get_connection
from psycopg2.extras import RealDictCursor
from logging_config import logger


"""
Vaal Taxi Fare API
ETL Extract Layer

Purpose:
Extract data from PostgreSQL database so it can
be cleaned, validated, analysed and loaded.

Source:
taxi_db PostgreSQL database
"""


def execute_query(query, params=None):

    connection = None
    cursor = None

    try:

        connection = get_connection()

        cursor = connection.cursor(
            cursor_factory=RealDictCursor
        )

        cursor.execute(
            query,
            params
        )

        data = cursor.fetchall()

        return data


    except Exception as error:

        logger.error(
            f"Extraction error: {error}"
        )

        raise


    finally:

        if cursor:
            cursor.close()

        if connection:
            connection.close()



def extract_locations():

    logger.info(
        "Extracting locations"
    )


    query = """

    SELECT

        id,
        name,
        latitude,
        longitude,
        area_type,
        created_at

    FROM locations

    ORDER BY name;


    """


    data = execute_query(query)


    logger.info(
        f"Extracted {len(data)} locations"
    )


    return data




def extract_associations():

    logger.info(
        "Extracting taxi associations"
    )


    query = """

    SELECT

        id,
        name,
        region,
        contact_person,
        contact_number,
        email,
        address,
        created_at

    FROM associations

    ORDER BY name;


    """


    data = execute_query(query)


    logger.info(
        f"Extracted {len(data)} associations"
    )


    return data



def extract_routes():

    logger.info(
        "Extracting taxi routes"
    )


    query = """

    SELECT

        r.id,

        o.name AS origin,

        d.name AS destination,

        a.name AS association,

        r.distance_km,

        r.is_active,

        r.created_at


    FROM routes r


    JOIN locations o

        ON r.origin_id = o.id


    JOIN locations d

        ON r.destination_id = d.id


    LEFT JOIN associations a

        ON r.association_id = a.id


    ORDER BY origin, destination;


    """


    data = execute_query(query)


    logger.info(
        f"Extracted {len(data)} routes"
    )


    return data




def extract_current_fares():

    logger.info(
        "Extracting current fares"
    )


    query = """

    SELECT

        origin,

        destination,

        fare,

        currency,

        effective_from,

        association


    FROM v_route_fares


    ORDER BY origin, destination;


    """


    data = execute_query(query)


    logger.info(
        f"Extracted {len(data)} current fares"
    )


    return data





def extract_fare_history():

    logger.info(
        "Extracting fare history"
    )


    query = """

    SELECT


        fh.id,

        o.name AS origin,

        d.name AS destination,

        fh.passenger_type,

        fh.old_fare,

        fh.new_fare,

        fh.increase_amount,

        fh.increase_percentage,

        fh.effective_date,

        fh.notes


    FROM fare_history fh


    JOIN routes r

        ON fh.route_id = r.id


    JOIN locations o

        ON r.origin_id = o.id


    JOIN locations d

        ON r.destination_id = d.id


    ORDER BY fh.effective_date DESC;


    """


    data = execute_query(query)


    logger.info(
        f"Extracted {len(data)} fare history records"
    )


    return data




def extract_sources():

    logger.info(
        "Extracting data sources"
    )


    query = """

    SELECT

        id,

        name,

        source_type,

        reliability_score,

        contact,

        notes,

        created_at


    FROM data_sources

    ORDER BY created_at DESC;


    """


    data = execute_query(query)


    logger.info(
        f"Extracted {len(data)} sources"
    )


    return data




def extract_all():


    logger.info(
        "Starting full database extraction"
    )


    extracted_data = {


        "locations":
            extract_locations(),


        "associations":
            extract_associations(),


        "routes":
            extract_routes(),


        "fares":
            extract_current_fares(),


        "fare_history":
            extract_fare_history(),


        "sources":
            extract_sources()


    }


    logger.info(
        "Database extraction completed"
    )


    return extracted_data