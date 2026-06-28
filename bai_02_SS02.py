"""
Phần 1: Phân tích lỗi
Endpoint hiện tại trong source code: @app.get("/student")

Vì sao gọi GET /students bị lỗi 404: Vì trong code không hề khai báo route /students, nên khi tester gọi /students thì server không tìm thấy → trả về 404 Not Found.

Vì sao tên endpoint /student chưa phù hợp: /student là số ít, thường dùng để lấy thông tin một sinh viên. Trong khi yêu cầu nghiệp vụ là lấy toàn bộ danh sách sinh viên, nên phải dùng số nhiều /students.

Vì sao dòng return students[0] chưa đúng: Lệnh này chỉ trả về phần tử đầu tiên trong danh sách (một sinh viên duy nhất), không phải toàn bộ danh sách.

API đúng theo yêu cầu khách hàng nên có đường dẫn là gì: GET /students.

Phần 2: Sửa lỗi
Code sửa lại để đáp ứng yêu cầu:
"""

from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "An"},
    {"id": 2, "name": "Binh"},
    {"id": 3, "name": "Cuong"}
]

@app.get("/students")
def get_students():
    return students

