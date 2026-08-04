from logging_config import logger


"""
Vaal Taxi Fare API
ETL Validation Layer

Purpose:
Check transformed data before loading it
back into PostgreSQL.
"""


def validate_locations(locations):

    logger.info(
        "Validating locations"
    )


    valid = []


    for location in locations:

        if not location["name"]:

            logger.warning(
                "Location without name removed"
            )

            continue


        if (
            location["latitude"] < -90
            or location["latitude"] > 90
        ):

            logger.warning(
                f"Invalid latitude: {location['name']}"
            )

            continue


        if (
            location["longitude"] < -180
            or location["longitude"] > 180
        ):

            logger.warning(
                f"Invalid longitude: {location['name']}"
            )

            continue


        valid.append(location)



    logger.info(
        f"{len(valid)} valid locations"
    )


    return valid



def validate_associations(associations):

    logger.info(
        "Validating associations"
    )


    valid = []


    for association in associations:


        if not association["name"]:

            logger.warning(
                "Association without name removed"
            )

            continue


        valid.append(
            association
        )


    logger.info(
        f"{len(valid)} valid associations"
    )


    return valid




def validate_routes(routes):

    logger.info(
        "Validating routes"
    )


    valid = []

    seen = set()


    for route in routes:


        route_key = (

            route["origin"],

            route["destination"]

        )


        # Remove duplicates

        if route_key in seen:

            logger.warning(
                f"Duplicate route removed: {route_key}"
            )

            continue


        seen.add(route_key)



        if (
            not route["origin"]
            or not route["destination"]
        ):

            logger.warning(
                "Route missing location"
            )

            continue



        valid.append(route)



    logger.info(
        f"{len(valid)} valid routes"
    )


    return valid




def validate_fares(fares):

    logger.info(
        "Validating fares"
    )


    valid = []


    for fare in fares:


        if fare["fare"] <= 0:

            logger.warning(
                f"Invalid fare removed: {fare}"
            )

            continue



        if fare["fare"] > 500:

            logger.warning(
                f"Unrealistic fare removed: {fare}"
            )

            continue



        valid.append(fare)



    logger.info(
        f"{len(valid)} valid fares"
    )


    return valid




def validate_fare_history(history):

    logger.info(
        "Validating fare history"
    )


    valid = []


    for record in history:


        if record["new_fare"] <= 0:

            logger.warning(
                "Invalid new fare removed"
            )

            continue



        if record["old_fare"] < 0:

            logger.warning(
                "Invalid old fare removed"
            )

            continue



        if (
            record["increase_percentage"]
            < -100
        ):

            logger.warning(
                "Invalid percentage removed"
            )

            continue



        valid.append(record)



    logger.info(
        f"{len(valid)} valid fare history records"
    )


    return valid



def validate_all(data):


    logger.info(
        "Starting complete validation"
    )


    validated_data = {


        "locations":
            validate_locations(
                data["locations"]
            ),


        "associations":
            validate_associations(
                data["associations"]
            ),


        "routes":
            validate_routes(
                data["routes"]
            ),


        "fares":
            validate_fares(
                data["fares"]
            ),


        "fare_history":
            validate_fare_history(
                data["fare_history"]
            ),


        "sources":
            data["sources"]

    }


    logger.info(
        "Validation completed successfully"
    )


    return validated_data 