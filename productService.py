from sqlalchemy.orm import Session

from models import ProductModel
from schema import ProductUpdate
from exceptions import AppException


# Cập nhật thông tin sản phẩm theo product_id
def update_product(db: Session, product_id: int, product_update: ProductUpdate):
    # Tìm sản phẩm trong database theo id
    product = db.query(ProductModel).filter(
        ProductModel.id == product_id
    ).first()

    # Nếu không tìm thấy, trả về lỗi 404 Not Found
    if product is None:
        raise AppException(status_code=404, message="Không tìm thấy sản phẩm")

    # Cập nhật dữ liệu mới vào bản ghi cũ
    product.name = product_update.name
    product.price = product_update.price

    # Lưu thay đổi thật vào MySQL
    db.commit()

    # Lấy lại dữ liệu mới nhất từ database sau khi commit
    db.refresh(product)

    return product
