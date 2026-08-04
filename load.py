from database import get_connection
from logging_config import logger


"""
Vaal Taxi Fare API
ETL Load Layer

Purpose:
Load validated taxi data back into PostgreSQL.

The load process:
- Updates existing records
- Inserts new records
- Keeps historical fare changes
"""


def load_locations(locations):

    logger.info(
        "Loading locations"
    )


    connection = get_connection()

    cursor = connection.cursor()


    try:

        for location in locations:

            cursor.execute(
                """
                INSERT INTO locations
                (
                    name,
                    latitude,
                    longitude,
                    area_type
                )

                VALUES
                (
                    %s,
                    %s,
                    %s,
                    %s
                )

                ON CONFLICT(name)

                DO UPDATE SET

                latitude = EXCLUDED.latitude,

                longitude = EXCLUDED.longitude,

                area_type = EXCLUDED.area_type;

                """,

                (
                    location["name"],
                    location["latitude"],
                    location["longitude"],
                    location["area_type"]
                )
            )


        connection.commit()


        logger.info(
            f"Loaded {len(locations)} locations"
        )


    finally:

        cursor.close()

        connection.close()




def load_associations(associations):


    logger.info(
        "Loading associations"
    )


    connection = get_connection()

    cursor = connection.cursor()


    try:

        for association in associations:


            cursor.execute(

                """

                INSERT INTO associations

                (
                    name,
                    region,
                    contact_person,
                    contact_number,
                    email,
                    address
                )


                VALUES

                (
                    %s,%s,%s,%s,%s,%s
                )


                ON CONFLICT(name)

                DO NOTHING;


                """,

                (

                    association["name"],

                    association["region"],

                    association["contact_person"],

                    association["contact_number"],

                    association["email"],

                    association["address"]

                )

            )


        connection.commit()


        logger.info(
            f"Loaded {len(associations)} associations"
        )


    finally:

        cursor.close()

        connection.close()




def load_fares(fares):


    logger.info(
        "Loading fares"
    )


    connection = get_connection()

    cursor = connection.cursor()


    try:


        for fare in fares:


            cursor.execute(

            """

            UPDATE fares

            SET

            amount = %s,

            effective_from = %s


            FROM routes r

            JOIN locations o

            ON r.origin_id=o.id


            JOIN locations d

            ON r.destination_id=d.id


            WHERE fares.route_id=r.id

            AND o.name=%s

            AND d.name=%s;


            """,

            (

                fare["fare"],

                fare["effective_from"],

                fare["origin"],

                fare["destination"]

            )

            )


        connection.commit()


        logger.info(
            f"Updated {len(fares)} fares"
        )


    finally:

        cursor.close()

        connection.close()



def load_fare_history(history):


    logger.info(
        "Loading fare history"
    )


    connection = get_connection()

    cursor = connection.cursor()


    try:


        for record in history:


            cursor.execute(

            """

            INSERT INTO fare_history

            (

            route_id,

            passenger_type,

            old_fare,

            new_fare,

            increase_amount,

            increase_percentage,

            effective_date,

            notes

            )


            SELECT

            r.id,

            %s,

            %s,

            %s,

            %s,

            %s,

            %s,

            %s


            FROM routes r


            JOIN locations o

            ON r.origin_id=o.id


            JOIN locations d

            ON r.destination_id=d.id



            WHERE o.name=%s

            AND d.name=%s



            ON CONFLICT

            (

            route_id,

            passenger_type,

            effective_date

            )

            DO NOTHING;


            """,

            (

                "adult",

                record["old_fare"],

                record["new_fare"],

                record["increase_amount"],

                record["increase_percentage"],

                record["effective_date"],

                record["notes"],

                record["origin"],

                record["destination"]

            )

            )


        connection.commit()


        logger.info(
            f"Loaded {len(history)} history records"
        )


    finally:


        cursor.close()

        connection.close()





def load_all(data):


    logger.info(
        "Starting complete database load"
    )


    load_locations(
        data["locations"]
    )


    load_associations(
        data["associations"]
    )


    load_fares(
        data["fares"]
    )


    load_fare_history(
        data["fare_history"]
    )


    logger.info(
        "ETL load completed successfully"
    )