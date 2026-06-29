from fastapi import FastAPI
app = FastAPI()
students = ["An","Binh","Cuong"]
@app.get("/students")
def get_students():
    return students
# giai thich
# Luồng xử lý khi gọi GET /getStudents khi ng dùng truy cập fastapi sẽ thực hiện lần lượt nhận request tìm route gọi hàm hàm trả về client dưới dạng JSON Strinj
# FastAPI không nên trả về string trong API JSON vì api dùng để trao đổi dữ liệu giữa back và fonent vì fronent không thể huyệt danh sách bằng for hiển thị từng sinh viên hay thêm sửa xoá được
# thiết kế REST endpoint lỗi vì có động từ get dùng CamelCase và không biểu diễn tài nguyên