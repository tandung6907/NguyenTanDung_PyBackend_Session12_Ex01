from pydantic import BaseModel


# Schema dữ liệu client gửi lên để cập nhật sản phẩm
class ProductUpdate(BaseModel):
    name: str
    price: float


# Schema dữ liệu trả về cho client sau khi cập nhật thành công
class ProductResponse(BaseModel):
    id: int
    sku: str
    name: str
    price: float

    class Config:
        from_attributes = True
