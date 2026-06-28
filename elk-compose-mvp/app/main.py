import json
import logging
import os
import socket
import time
from random import randint

from fastapi import FastAPI, Request
from pythonjsonlogger import jsonlogger


LOGSTASH_HOST = os.getenv("LOGSTASH_HOST", "localhost")
LOGSTASH_PORT = int(os.getenv("LOGSTASH_PORT", "5000"))


class LogstashTCPHandler(logging.Handler):
    def emit(self, record: logging.LogRecord) -> None:
        try:
            log_entry = self.format(record) + "\n"

            with socket.create_connection(
                (LOGSTASH_HOST, LOGSTASH_PORT),
                timeout=1,
            ) as sock:
                sock.sendall(log_entry.encode("utf-8"))

        except Exception:
            pass


logger = logging.getLogger("fastapi-demo")
logger.setLevel(logging.INFO)

formatter = jsonlogger.JsonFormatter(
    "%(asctime)s %(levelname)s %(name)s %(message)s %(path)s %(method)s %(status_code)s %(duration_ms)s"
)

stream_handler = logging.StreamHandler()
stream_handler.setFormatter(formatter)

logstash_handler = LogstashTCPHandler()
logstash_handler.setFormatter(formatter)

logger.addHandler(stream_handler)
logger.addHandler(logstash_handler)

app = FastAPI(title="ELK FastAPI MVP")


@app.middleware("http")
async def logging_middleware(request: Request, call_next):
    start = time.time()

    response = await call_next(request)

    duration_ms = round((time.time() - start) * 1000, 2)

    logger.info(
        "http_request",
        extra={
            "path": request.url.path,
            "method": request.method,
            "status_code": response.status_code,
            "duration_ms": duration_ms,
        },
    )

    return response


@app.get("/")
def root():
    return {"message": "ELK FastAPI MVP"}


@app.get("/ok")
def ok():
    logger.info("business_event_ok")
    return {"status": "ok"}


@app.get("/slow")
def slow():
    delay = randint(1, 3)
    time.sleep(delay)

    logger.warning(
        "slow_request_detected",
        extra={
            "duration_ms": delay * 1000,
            "status_code": 200,
        },
    )

    return {"status": "slow", "delay": delay}


@app.get("/error")
def error():
    logger.error(
        "fake_error_for_elk_demo",
        extra={
            "status_code": 500,
        },
    )

    return {"status": "error"}