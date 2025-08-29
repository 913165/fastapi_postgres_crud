from fastapi import APIRouter, Depends, HTTPException, Path
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from typing import List
from db import Product, get_db
from pydantic import BaseModel, Field

router = APIRouter()

class ProductCreate(BaseModel):
    name: str = Field(..., example="Laptop")
    price: float = Field(..., example=999.99)
    description: str = Field(None, example="A high-end gaming laptop")


@router.get("/products", response_model=List[dict])
async def get_products(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Product))
    products = result.scalars().all()
    # Convert SQLAlchemy objects to dicts for JSON serialization
    return [
        {
            "id": p.id,
            "name": p.name,
            "price": float(p.price),
            "description": p.description
        } for p in products
    ]


@router.get("/products/{product_id}", response_model=dict)
async def get_product_by_id(product_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Product).where(Product.id == product_id))
    product = result.scalar_one_or_none()
    if product is None:
        return {"detail": "Product not found"}
    return {
        "id": product.id,
        "name": product.name,
        "price": float(product.price),
        "description": product.description
    }


@router.post("/products", response_model=dict, status_code=201)
async def create_product(
    product: ProductCreate,
    db: AsyncSession = Depends(get_db)
):
    # db_product = Product(name=product.name, price=product.price, description=product.description)
    db_product = Product(**product.model_dump(exclude_unset=True))
    db.add(db_product)
    await db.commit()
    await db.refresh(db_product)
    return {
        "id": db_product.id,
        "name": db_product.name,
        "price": float(db_product.price),
        "description": db_product.description
    }


@router.put("/products/{product_id}", response_model=dict)
async def update_product(
    product_id: int = Path(..., description="The ID of the product to update"),
    product: ProductCreate = None,
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(select(Product).where(Product.id == product_id))
    db_product = result.scalar_one_or_none()
    if db_product is None:
        return {"detail": "Product not found"}
    for key, value in product.model_dump(exclude_unset=True).items():
        setattr(db_product, key, value)
    db.add(db_product)
    await db.commit()
    await db.refresh(db_product)
    return {
        "id": db_product.id,
        "name": db_product.name,
        "price": float(db_product.price),
        "description": db_product.description
    }


@router.delete("/products/{product_id}", response_model=dict)
async def delete_product(product_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Product).where(Product.id == product_id))
    db_product = result.scalar_one_or_none()
    if db_product is None:
        return {"detail": "Product not found"}
    await db.delete(db_product)
    await db.commit()
    return {"detail": f"Product {product_id} deleted successfully"}
