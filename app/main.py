from fastapi import FastAPI

from app.api.tag_routes import (
    router as tag_router
)



from app.api.document_routes import (
    router as document_router
)



app = FastAPI()

app.include_router(
    document_router
)

app.include_router(
    tag_router
)


@app.get("/")
def health_check():

    return {
        "status": "running"
    }

