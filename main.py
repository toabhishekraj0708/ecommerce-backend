from fastapi import FastAPI
import uvicorn

from api.user_api import user
from api.product_api import product

app = FastAPI(
    title="User and Product Management API",
    description="JWT-protected API for managing users and products.",
    version="1.0.0",
)
app.include_router(user)
app.include_router(product)


if __name__ == "__main__":
    uvicorn.run("main:app",host="0.0.0.0",port=7300,reload=True)




