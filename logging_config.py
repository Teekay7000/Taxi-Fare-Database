import logging
import os

from config import LOG_LEVEL


os.makedirs(
    "logs",
    exist_ok=True
)


logging.basicConfig(

    level=LOG_LEVEL,

    format=
    "%(asctime)s | %(levelname)s | %(message)s",

    handlers=[

        logging.FileHandler(
            "logs/app.log"
        ),

        logging.StreamHandler()

    ]

)


logger = logging.getLogger(
    "vaal_taxi_api"
)