# 1. Phân tích lỗi
# Input:
# - Request Body (JSON) gồm:
#   + full_name
#   + email
#   + age
#   + course
#   + phone
# Output:
# - Thành công: thêm học viên và trả về thông tin học viên.
# - Thất bại:
#   + Thiếu trường bắt buộc.
#   + Email sai định dạng.
#   + Email đã tồn tại.

# Đề xuất giải pháp
# Giải pháp 1:
# - Nhận dữ liệu bằng dict.
# - Tự kiểm tra từng trường bằng câu lệnh if.
# Giải pháp 2:
# - Sử dụng Pydantic (BaseModel) để validate dữ liệu.
# - Chỉ kiểm tra email trùng bằng code.

# 2. So sánh
# So sánh hai giải pháp:

# Tiêu chí                 Giải pháp 1 (dict + if)      Giải pháp 2 (Pydantic)
# Độ dễ hiểu               Trung bình                   Dễ
# Số lượng code            Nhiều                        Ít
# Khả năng kiểm soát lỗi   Thấp                         Cao
# Cấu trúc dữ liệu         Không rõ ràng                Rõ ràng

# Lựa chọn:
# Chọn giải pháp 2 (Pydantic).

# Lý do:
# - FastAPI hỗ trợ Pydantic mặc định.
# - Tự động kiểm tra dữ liệu đầu vào.
# - Code ngắn gọn, dễ đọc và dễ bảo trì.
# - Giảm số lượng câu lệnh if cần viết.
# - Dễ mở rộng khi bổ sung thêm trường hoặc quy tắc validate.

# Triển khai code
from fastapi import FastAPI
from pydantic import BaseModel, EmailStr, Field

app = FastAPI()

students = [
    {
        "full_name": "Existing User",
        "email": "existing@gmail.com",
        "age": 21,
        "course": "python",
        "phone": "0123456789"
    }
]


class Student(BaseModel):
    full_name: str = Field(..., min_length=3)
    email: EmailStr
    age: int
    course: str
    phone: str


@app.post("/students")
def create_student(student: Student):

    for s in students:
        if s["email"] == student.email:
            return {
                "detail": "Email đã tồn tại trong hệ thống"
            }

    students.append(student.model_dump())

    return {
        "message": "Thêm học viên thành công",
        "student": student
    }
