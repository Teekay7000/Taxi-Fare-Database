from dotenv import load_dotenv
import os


load_dotenv()


APP_NAME = os.getenv(
    "APP_NAME",
    "Vaal Taxi Fare API"
)


APP_VERSION = os.getenv(
    "APP_VERSION",
    "1.0.0"
)


ENVIRONMENT = os.getenv(
    "ENVIRONMENT",
    "development"
)


DEBUG = os.getenv(
    "DEBUG",
    "False"
)


DATABASE_CONFIG = {

    "host": os.getenv("DB_HOST"),

    "port": os.getenv("DB_PORT"),

    "database": os.getenv("DB_NAME"),

    "user": os.getenv("DB_USER"),

    "password": os.getenv("DB_PASSWORD")
}


LOG_LEVEL = os.getenv(
    "LOG_LEVEL",
    "INFO"
)


LOG_FILE = os.getenv(
    "LOG_FILE",
    "logs/app.log"
)


ERROR_LOG_FILE = os.getenv(
    "ERROR_LOG_FILE",
    "logs/error.log"
)