from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from app.routers import usuarios_router, trilhas_router
from app.exceptions import ItemNaoEncontradoException

app = FastAPI(
    title="API - Global Solution 2025",
    description="API RESTful para a plataforma de Upskilling/Reskilling 2030+",
    version="0.0.1"
)

@app.exception_handler(ItemNaoEncontradoException)
async def item_nao_encontrado_exception_handler(request: Request, exc: ItemNaoEncontradoException):
    return JSONResponse(
        status_code=404,
        content={"message": exc.message},
    )

app.include_router(usuarios_router.router)
app.include_router(trilhas_router.router)

@app.get("/")
def read_root():
    return {"message": "API de Upskilling/Reskilling 2030+ está no ar!"}