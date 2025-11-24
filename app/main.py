from fastapi import FastAPI, HTTPException, status

app = FastAPI(title="Supermarket API")

database = {
    1: {"id": 1, "name": "Arroz 5kg Tipo 1", "price": 21.90},
    2: {"id": 2, "name": "Feijão Carioca 1kg", "price": 7.50},
    3: {"id": 3, "name": "Macarrão Espaguete 500g", "price": 4.20},
    4: {"id": 4, "name": "Óleo de Soja 900ml", "price": 6.80},
    5: {"id": 5, "name": "Açúcar Refinado 1kg", "price": 4.10},
    6: {"id": 6, "name": "Café Torrado e Moído 500g", "price": 12.90},
    7: {"id": 7, "name": "Leite Integral 1L", "price": 4.99},
    8: {"id": 8, "name": "Biscoito Recheado 130g", "price": 2.50},
    9: {"id": 9, "name": "Manteiga 200g", "price": 9.70},
    10: {"id": 10, "name": "Queijo Mussarela 500g", "price": 19.90},
    11: {"id": 11, "name": "Detergente Líquido 500ml", "price": 1.89},
    12: {"id": 12, "name": "Sabão em Pó 1kg", "price": 9.99},
    13: {"id": 13, "name": "Papel Higiênico (12 rolos)", "price": 14.50},
    14: {"id": 14, "name": "Shampoo 350ml", "price": 8.20},
    15: {"id": 15, "name": "Desodorante Aerosol 150ml", "price": 11.40},
}

@app.get("/products/{product_id}")
def search_product(product_id: int):
    if product_id in database:
        return database[product_id]

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Product not found"
    )
