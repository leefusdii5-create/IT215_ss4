# Phân tích lỗi
# 1. Input:
# - Query Parameter keyword (string, không bắt buộc).
# - Query Parameter max_price (float, không bắt buộc).

# 2. Output:
# - Trả về danh sách sản phẩm phù hợp điều kiện tìm kiếm và lọc.
# - Nếu không có query parameter thì trả về toàn bộ sản phẩm.
# - Nếu max_price < 0 thì trả về:
#   {"detail": "max_price không được âm"}

# 3. Đề xuất giải pháp:
# - Kiểm tra max_price, nếu nhỏ hơn 0 thì trả về thông báo lỗi.
# - Duyệt qua danh sách products.
# - Nếu có keyword thì tìm kiếm theo tên (không phân biệt hoa thường).
# - Nếu có max_price thì lọc sản phẩm có giá <= max_price.
# - Trả về danh sách kết quả.

# 4. Các bước xử lý:
# - Nhận keyword và max_price từ Query Parameters.
# - Kiểm tra giá trị max_price.
# - Duyệt danh sách products.
# - Áp dụng điều kiện tìm kiếm và lọc.
# - Trả về danh sách sản phẩm phù hợp.

# Sửa code
from fastapi import FastAPI

app = FastAPI()

products = [
    {"id": 1, "name": "Laptop", "price": 15000000},
    {"id": 2, "name": "Mouse", "price": 200000},
    {"id": 3, "name": "Keyboard", "price": 500000},
    {"id": 4, "name": "Monitor", "price": 3000000}
]

@app.get("/products")
def get_products(keyword: str = None, max_price: float = None):
    if max_price is not None and max_price < 0:
        return {
            "detail": "max_price không được âm"
        }

    result = []

    for product in products:
        if keyword is not None:
            if keyword.lower() not in product["name"].lower():
                continue

        if max_price is not None:
            if product["price"] > max_price:
                continue

        result.append(product)

    return result
