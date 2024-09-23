
import logging
from configs import logging_config  # Ensure this imports the logging configuration
import uvicorn
from fastapi import FastAPI, HTTPException, Request, status
from os import listdir
from os.path import isfile, join
import importlib
from pydantic import BaseModel
from fastapi.responses import JSONResponse
from fastapi.openapi.docs import get_swagger_ui_html
from fastapi.exceptions import RequestValidationError
from contextlib import asynccontextmanager
from api.middlewares.jwt_middleware import JWTMiddleware
from fastapi.middleware.cors import CORSMiddleware

# Import MySQLConnection
from util.mysql_connection import mysql_connection

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup event
    await mysql_connection.init_pool()  # Ensure the pool is initialized
    await mysql_connection.check_connection()
    yield
    # No specific shutdown event needed for now

# Create server app for api with lifespan context
app = FastAPI(lifespan=lifespan)


# Add CORS middleware if your API is accessed from external domains
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Change this to specific domains if needed
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Add the JWT middleware
app.add_middleware(JWTMiddleware)


# Optional: Define a startup event (if needed, like for openapi modification)
# @app.on_event("startup")
# async def startup():
#     openapi_schema = app.openapi()
#     openapi_schema["components"]["securitySchemes"]["bearerAuth"] = {
#         "type": "http",
#         "scheme": "bearer",
#         "bearerFormat": "JWT"
#     }
#     for path in openapi_schema["paths"].values():
#         for method in path.values():
#             method["security"] = [{"bearerAuth": []}]
#     app.openapi_schema = openapi_schema



@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    print('Validation Error ', exc.errors())
    errors = [{"field": e["loc"][-1], "error": e["msg"]} for e in exc.errors()]
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={"errors": errors},
    )



@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    err = exc.detail
    if type(err) == 'dict':
        err = err.get('message', err)
    return JSONResponse(content={"errors": err, "data": {}}, status_code=exc.status_code)



@app.get('/ping')
async def process_query():
    try:
        return JSONResponse(status_code=200, content={'data': "pong"})
    except Exception as e:
        return JSONResponse(status_code=500, content={'data': str(e)})



# Dynamically import all route files from the routes directory
routes_dir = "api/routers"
route_files = [f for f in listdir(routes_dir) if isfile(join(routes_dir, f)) and f.endswith(".py")]

for route_file in route_files:
    module_name = f"api.routers.{route_file[:-3]}"  # Strip ".py" extension
    route_module = importlib.import_module(module_name)
    app.include_router(route_module.router)



if __name__ == "__main__":
    # Use this instead of uvicorn.run
    import os
    os.system("uvicorn main:app --host 0.0.0.0 --port 5050 --reload")
