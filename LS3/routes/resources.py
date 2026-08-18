from fastapi import APIRouter, Depends, HTTPException, status
from core.security import get_current_user, require_admin
from database.db_mock import resources_db
from models.user_model import ResourceCreate

router = APIRouter(prefix="/resources", tags=["Resources"])

@router.get("")
def get_resources(current_user: dict = Depends(get_current_user)):
    if current_user["role"] == "admin":
        return resources_db
    else:
        published_resources = [r for r in resources_db if r["is_published"]]
        return published_resources

@router.get("/{resource_id}")
def get_resource_detail(resource_id: int, current_user: dict = Depends(get_current_user)):
    resource = next((r for r in resources_db if r["id"] == resource_id), None)
    
    # bẫy 5
    if not resource:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Không tìm thấy tài nguyên")
    
    if current_user["role"] != "admin" and not resource["is_published"]:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Không tìm thấy tài nguyên")
        
    return resource

@router.post("", status_code=status.HTTP_201_CREATED)
def create_resource(resource_in: ResourceCreate, admin_user: dict = Depends(require_admin)):
    new_id = max([r["id"] for r in resources_db], default=0) + 1
    new_resource = {
        "id": new_id,
        "title": resource_in.title,
        "description": resource_in.description,
        "url": resource_in.url,
        "is_published": resource_in.is_published,
        "created_by": admin_user["username"]
    }
    resources_db.append(new_resource)
    return new_resource

@router.patch("/{resource_id}/publish")
def toggle_publish_resource(resource_id: int, admin_user: dict = Depends(require_admin)):
    resource = next((r for r in resources_db if r["id"] == resource_id), None)
    if not resource:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Không tìm thấy tài nguyên")
    
    resource["is_published"] = not resource["is_published"]
    return {
        "message": "Đã cập nhật trạng thái xuất bản thành công",
        "resource": resource
    }

@router.delete("/{resource_id}")
def delete_resource(resource_id: int, admin_user: dict = Depends(require_admin)):
    global resources_db
    resource = next((r for r in resources_db if r["id"] == resource_id), None)
    if not resource:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Không tìm thấy tài nguyên")
    
    resources_db = [r for r in resources_db if r["id"] != resource_id]
    return {"message": f"Đã xóa thành công tài nguyên có ID {resource_id}"}