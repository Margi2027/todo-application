#from fastapi import FastAPI

#from app.api.todo_routes import router
#from app.database.scylla import initialize_database

#app = FastAPI(
#    title="Todo API"
#)


#@app.on_event("startup")
#def startup():

#    initialize_database()


#app.include_router(router)


#@app.get("/")
#def health():

#    return {
#        "status": "healthy"
#    }



from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

from app.api.todo_routes import router
from app.database.scylla import initialize_database

app = FastAPI(
    title="Todo Application"
)

app.include_router(router)

app.mount(
    "/static",
    StaticFiles(directory="frontend"),
    name="static"
)


@app.get("/")
def home():
    return FileResponse(
        "frontend/index.html"
    )


@app.on_event("startup")
def startup():
    initialize_database()
