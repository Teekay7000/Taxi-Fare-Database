from logging_config import logger


"""
Vaal Taxi Fare API
ETL Transform Layer

Purpose:
Clean extracted taxi data and prepare it
for validation and loading.
"""


# ==========================================================
# Transform Locations
# ==========================================================

def transform_locations(locations):

    logger.info(
        "Transforming locations"
    )

    transformed = []


    for location in locations:

        location["name"] = (
            location["name"]
            .strip()
            .title()
        )


        if location["area_type"]:

            location["area_type"] = (
                location["area_type"]
                .strip()
                .lower()
            )


        transformed.append(location)


    logger.info(
        f"Transformed {len(transformed)} locations"
    )


    return transformed




# ==========================================================
# Transform Associations
# ==========================================================

def transform_associations(associations):

    logger.info(
        "Transforming associations"
    )


    transformed = []


    for association in associations:


        association["name"] = (
            association["name"]
            .strip()
        )


        if association["region"]:

            association["region"] = (
                association["region"]
                .strip()
                .title()
            )


        transformed.append(association)


    logger.info(
        f"Transformed {len(transformed)} associations"
    )


    return transformed




# ==========================================================
# Transform Routes
# ==========================================================

def transform_routes(routes):

    logger.info(
        "Transforming routes"
    )


    transformed = []


    for route in routes:


        route["origin"] = (
            route["origin"]
            .strip()
            .title()
        )


        route["destination"] = (
            route["destination"]
            .strip()
            .title()
        )


        if route["distance_km"]:

            route["distance_km"] = float(
                route["distance_km"]
            )


        transformed.append(route)


    logger.info(
        f"Transformed {len(transformed)} routes"
    )


    return transformed




# ==========================================================
# Transform Current Fares
# ==========================================================

def transform_fares(fares):

    logger.info(
        "Transforming fares"
    )


    transformed = []


    for fare in fares:


        fare["origin"] = (
            fare["origin"]
            .strip()
            .title()
        )


        fare["destination"] = (
            fare["destination"]
            .strip()
            .title()
        )


        fare["fare"] = float(
            fare["fare"]
        )


        transformed.append(fare)


    logger.info(
        f"Transformed {len(transformed)} fares"
    )


    return transformed




# ==========================================================
# Transform Fare History
# ==========================================================

def transform_fare_history(history):

    logger.info(
        "Transforming fare history"
    )


    transformed = []


    for record in history:


        record["origin"] = (
            record["origin"]
            .strip()
            .title()
        )


        record["destination"] = (
            record["destination"]
            .strip()
            .title()
        )


        record["old_fare"] = float(
            record["old_fare"]
        )


        record["new_fare"] = float(
            record["new_fare"]
        )


        # Recalculate increase
        record["increase_amount"] = (

            record["new_fare"]

            -

            record["old_fare"]

        )


        if record["old_fare"] > 0:

            record["increase_percentage"] = round(

                (

                    record["increase_amount"]

                    /

                    record["old_fare"]

                )

                * 100,

                2

            )


        else:

            record["increase_percentage"] = 0



        transformed.append(record)



    logger.info(
        f"Transformed {len(transformed)} fare history records"
    )


    return transformed




# ==========================================================
# Transform Everything
# ==========================================================

def transform_all(data):


    logger.info(
        "Starting complete transformation"
    )


    transformed_data = {


        "locations":
            transform_locations(
                data["locations"]
            ),


        "associations":
            transform_associations(
                data["associations"]
            ),


        "routes":
            transform_routes(
                data["routes"]
            ),


        "fares":
            transform_fares(
                data["fares"]
            ),


        "fare_history":
            transform_fare_history(
                data["fare_history"]
            ),


        "sources":
            data["sources"]

    }


    logger.info(
        "Transformation completed"
    )


    return transformed_data