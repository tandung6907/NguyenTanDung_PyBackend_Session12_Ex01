from fastapi import FastAPI, Depends, Request
from sqlalchemy.orm import Session

from database import get_db
from schema import ProductUpdate
from response import build_response
from exceptions import AppException, app_exception_handler
import productService

app = FastAPI()

# Đăng ký handler xử lý AppException
app.add_exception_handler(AppException, app_exception_handler)


# API cập nhật thông tin sản phẩm
@app.put("/products/{product_id}")
def update_product_api(
    product_id: int,
    product_update: ProductUpdate,
    request: Request,
    db: Session = Depends(get_db)
):
    # Gọi service xử lý logic cập nhật, service tự raise lỗi nếu không tìm thấy
    product = productService.update_product(db, product_id, product_update)

    # Trả về thông tin sản phẩm sau khi cập nhật thành công
    return build_response(
        status_code=200,
        message="Cập nhật sản phẩm thành công",
        data={
            "id": product.id,
            "sku": product.sku,
            "name": product.name,
            "price": product.price
        },
        error=None,
        path=str(request.url.path)
    )
