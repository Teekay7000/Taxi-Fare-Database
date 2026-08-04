from fastapi import FastAPI

from config import APP_NAME, APP_VERSION
from logging_config import logger

from location import router as location_router
from routes import router as routes_router
from fares import router as fares_router
from history import router as history_router
from associations import router as associations_router


app = FastAPI(

    title=APP_NAME,

    version=APP_VERSION,

    description=
    "Real taxi fares and routes for the Vaal Triangle region"

)


app.include_router(
    location_router
)

app.include_router(
    location_router
)

app.include_router(
    routes_router
)

app.include_router(
    fares_router
)

app.include_router(
    history_router
)

app.include_router(
    associations_router
)



@app.on_event("startup")
def startup():

    logger.info(
        "Vaal Taxi Fare API started"
    )



@app.get("/")
def home():

    return {

        "application": APP_NAME,

        "version": APP_VERSION,

        "status": "running"

    }