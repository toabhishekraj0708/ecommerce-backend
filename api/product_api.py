from fastapi import APIRouter, Depends, HTTPException, Response, status

from dao.product_repository import ProductRepository
from db.database import database
from model.dto.product_dto import ProductDTO
from service.auth_service import require_authenticated_user
from service.product_service import ProductService


product_service = ProductService(ProductRepository(database))

product = APIRouter(
    prefix="/products",
    tags=["Product"],
    dependencies=[Depends(require_authenticated_user)],
)


@product.get("/")
def get_products():
    return product_service.get_all_products()


@product.get("/{product_id}")
def get_product(product_id: str):
    result = product_service.get_product_by_id(product_id)
    if result is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return result


@product.post("/", status_code=status.HTTP_201_CREATED)
def create_product(product_dto: ProductDTO):
    return product_service.create_product(
        product_dto.category,
        product_dto.sub_category,
        product_dto.type,
        product_dto.brand,
        product_dto.specification,
        product_dto.price,
    )


@product.put("/{product_id}")
def update_product(product_id: str, product_dto: ProductDTO):
    if product_service.get_product_by_id(product_id) is None:
        raise HTTPException(status_code=404, detail="Product not found")

    return product_service.update_product(
        product_id,
        product_dto.category,
        product_dto.sub_category,
        product_dto.type,
        product_dto.brand,
        product_dto.specification,
        product_dto.price,
    )


@product.delete("/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_product(product_id: str):
    if product_service.delete_product(product_id) == 0:
        raise HTTPException(status_code=404, detail="Product not found")
    return Response(status_code=status.HTTP_204_NO_CONTENT)
