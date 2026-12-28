from fastapi import APIRouter,HTTPException
from backend.app.api.schemas import InventoryCreate,InventoryUpdate
from backend.app.db import repository

router = APIRouter(prefix="/api/inventory",tags=["inventory"])

@router.get("")
def list_items():
    return repository.list_inventory()

@router.post("",status_code=201)
def add_item(payload:InventoryCreate):
    data = payload.model_dump()
    data["perishable"] = int(data["perishable"])
    return repository.create_inventory(data)

@router.patch("/{item_id}")
def edit_item(item_id:int,payload:InventoryUpdate):
    data = payload.model_dump(exclude_unset=True)
    if data.get("perishable") is not None:
        data["perishable"] = int(data["perishable"])
    item = repository.update_inventory(item_id,data)
    if not item:
        raise HTTPException(404,"Inventory item not found")
    return item

@router.delete("/{item_id}",status_code=204)
def remove_item(item_id:int):
    if not repository.delete_inventory(item_id):
        raise HTTPException(404,"Inventory item not found")
