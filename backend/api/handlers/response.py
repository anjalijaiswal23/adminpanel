from fastapi.responses import JSONResponse
from configs.logging_config import logger


def send_response(data={}, message="Internal Server Error", status_code=500):
    if status_code >= 400 and status_code <= 499:
        logger.error(
            f" Sending  user error message to the frontend {message} with status_code {status_code}")
    elif status_code == 500:
        logger.error(
            f" Sending server error message to the frontend {message} with status_code {status_code}")

    return JSONResponse(content = {"message": message, "data": data, "status": status_code}, status_code = status_code)