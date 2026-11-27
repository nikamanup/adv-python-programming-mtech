from fastapi import FastAPI
import uvicorn

app = FastAPI()
items: dict[int, dict] = {}

@app.get("/")
async def read_root():
    return {"message": "Hello, World!"}

@app.post("/items/", status_code=201)
async def create_item(item: dict):
    item_id = max(items, default=0) + 1
    items[item_id] = {**item, "id": item_id}
#    return items[item_id]

@app.get("/items/{item_id}")
async def read_item(item_id: int):
    if item_id in items:
        return items[item_id]
    else:
        return {"error": "Item not found"}

@app.put("/items/{item_id}")
async def update_item(item_id: int, item: dict):
    if item_id in items:
        items[item_id].update(item)
        return items[item_id]
    else:
        return {"error": "Item not found"}

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
