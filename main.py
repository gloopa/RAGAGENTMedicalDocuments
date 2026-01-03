import logging
import inngest
import inngest.fast_api
from fastapi import FastAPI
from dotenv import load_dotenv
import os
import datetime
import uuid
from inngest.experimental import ai

load_dotenv() #loads all of ourenv variables
inngest_client = inngest.Inngest(
    appid = "ragagent",
    logging = logging.getLogger("uvicorn"),
    is_production=False,
    serializer= inngest.PydanticSerializer()
)

app = FastAPI()
