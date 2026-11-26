from uuid import UUID, uuid4

from fastapi import APIRouter, HTTPException, status

from .schemas import ProductCreate, ProductResponse

router = APIRouter(
    prefix="/api/v1/products",
    tags=["Products"],
)

products_db: dict[UUID, ProductResponse] = {}

@router.post("", response_model=ProductResponse, status_code=status.HTTP_201_CREATED)
async def create_product(product_in: ProductCreate):
    for product in products_db.values():
        if product.sku == product_in.sku:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Product already exists")

    product_id = uuid4()
    response = ProductResponse(
        id=product_id,
        **product_in.model_dump()
    )
    products_db[product_id] = response
    return response

@router.get("", response_model=list[ProductResponse])
async def get_products():
    return list(products_db.values())




