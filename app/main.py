import os
from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.responses import JSONResponse
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session
import traceback
from fastapi.exceptions import ResponseValidationError

from . import models, schemas, crud
from .database import engine, Base, get_db

app = FastAPI(title="Mid-Level E-Commerce API")


@app.on_event("startup")
def on_startup():
    # create tables if they don't exist
    Base.metadata.create_all(bind=engine)


@app.exception_handler(SQLAlchemyError)
def sqlalchemy_exception_handler(request, exc):
    return JSONResponse(status_code=500, content={"detail": str(exc)})


@app.exception_handler(ResponseValidationError)
def response_validation_exception_handler(request, exc: ResponseValidationError):
    # return details to help debugging response serialization issues
    try:
        errors = exc.errors()
    except Exception:
        errors = str(exc)
    return JSONResponse(status_code=500, content={"detail": errors})


@app.post("/products", status_code=status.HTTP_201_CREATED)
def create_product(product: schemas.ProductCreate, db: Session = Depends(get_db)):
    try:
        prod = crud.create_product(db, product)
        data = {
            "id": prod.id,
            "name": prod.name,
            "description": prod.description,
            "price": float(prod.price),
            "quantity": prod.quantity,
            "created_at": prod.created_at.isoformat() if prod.created_at is not None else None,
        }
        return JSONResponse(status_code=status.HTTP_201_CREATED, content=data)
    except Exception as e:
        return JSONResponse(status_code=500, content={"detail": str(e)})


@app.get("/products")
def read_products(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    try:
        products = crud.get_products(db, skip=skip, limit=limit)
        result = []
        for p in products:
            result.append({
                "id": p.id,
                "name": p.name,
                "description": p.description,
                "price": float(p.price),
                "quantity": p.quantity,
                "created_at": p.created_at.isoformat() if p.created_at is not None else None,
            })
        return JSONResponse(content=result)
    except Exception as e:
        return JSONResponse(status_code=500, content={"detail": str(e)})


@app.get("/products/{product_id}")
def read_product(product_id: int, db: Session = Depends(get_db)):
    try:
        product = crud.get_product(db, product_id)
        if not product:
            raise HTTPException(status_code=404, detail="Product not found")
        data = {
            "id": product.id,
            "name": product.name,
            "description": product.description,
            "price": float(product.price),
            "quantity": product.quantity,
            "created_at": product.created_at.isoformat() if product.created_at is not None else None,
        }
        return JSONResponse(content=data)
    except HTTPException:
        raise
    except Exception as e:
        return JSONResponse(status_code=500, content={"detail": str(e)})


@app.put("/products/{product_id}")
def update_product(product_id: int, product_in: schemas.ProductUpdate, db: Session = Depends(get_db)):
    try:
        prod = crud.update_product(db, product_id, product_in)
        data = {
            "id": prod.id,
            "name": prod.name,
            "description": prod.description,
            "price": float(prod.price),
            "quantity": prod.quantity,
            "created_at": prod.created_at.isoformat() if prod.created_at is not None else None,
        }
        return JSONResponse(status_code=status.HTTP_200_OK, content=data)
    except Exception as e:
        return JSONResponse(status_code=500, content={"detail": str(e)})


@app.delete("/products/{product_id}")
def delete_product(product_id: int, db: Session = Depends(get_db)):
    try:
        crud.delete_product(db, product_id)
        return {"detail": "Product deleted"}
    except Exception as e:
        return JSONResponse(status_code=500, content={"detail": str(e)})
