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
async def get_products(is_active: bool | None = None, search: str | None = None):
    products = list(products_db.values())

    if is_active is not None:
        filtered = []

        for product in products:
            if product.is_active == is_active:
                filtered.append(product)
        products = filtered

    if search is not None:
        filtered = []

        for product in products:
            if search.lower() in product.name.lower():
                filtered.append(product)
        products = filtered
    return products

@router.get("/{product_id}", response_model=ProductResponse)
async def get_product(product_id: UUID):
    product = products_db.get(product_id)
    if product is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")
    return product

@router.delete("/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_product(product_id: UUID):
    if product_id not in products_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")
    products_db.pop(product_id)



