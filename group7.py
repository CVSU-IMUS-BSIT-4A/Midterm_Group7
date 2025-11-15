from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field
from typing import Optional, Dict
from datetime import date

app = FastAPI()

class ItemCreate(BaseModel):
    name: str
    location_found: str
    date_found: date

class ItemUpdate(BaseModel):
    name: str
    location_found: str
    date_found: date
    claimed: bool
    owner_phone: Optional[str] = None

class Item(BaseModel):
    id: int
    name: str
    location_found: str
    date_found: date
    claimed: bool
    owner_phone: Optional[str] = None

current_id = 3
item_db = [
    Item(id=1, name="Joe", location_found="Imus", date_found=date.today(), claimed=False),
    Item(id=2, name="John", location_found="Gentri", date_found=date.today(), claimed=False),
    Item(id=2, name="Hank", location_found="Bacoor", date_found=date.today(), claimed=False),
]

@app.post("/items", status_code=201)
def create_item(data:ItemCreate):
    global current_id

    item = Item(
        id=current_id,
        name=data.name,
        location_found=data.location_found,
        date_found=data.date_found,
        claimed=False,
        owner_phone=None
    )

    item_db.append(item)
    current_id += 1
    return item

@app.get("/items")
def list_items(
    q: Optional[str] = Query(default=None),
    claimed: Optional[bool] = None,
    skip: int = 0,
    limit: int = 20
):
    results = item_db

    if q:
        results = [x for x in results if q.lower() in x.name.lower() or q.lower() in x.location_found.lower()]
    if claimed is not None:
        results = [x for x in results if x.claimed == claimed]
    return results[skip:skip+limit]

@app.get("/items/{item_id}")
def get_item(item_id: int): 
    for item in item_db:
        if item.id == item_id:
            return item
    raise HTTPException(status_code=404, detail="Item not found")

@app.put("/items/{item_id}")
def update_item(item_id: int, data: ItemUpdate):
    for index, item in enumerate(item_db):
        if item.id == item_id:
            new_item = Item(
                id=item.id,
                name=data.name,
                location_found=data.location_found,
                date_found=data.date_found,
                claimed=data.claimed,
                owner_phone=data.owner_phone
            )
            item_db[index] = new_item
            return new_item
    raise HTTPException(status_code=404, detail="Item not found")

@app.delete("/items/{item_id}", status_code=204)
def delete_item(item_id: int):
    for index, item in enumerate(item_db):
        if item.id == item_id:
            del item_db[index]
            return None
    raise HTTPException(status_code=404, detail="Item not found")
