# input của bài là danh sách sinh viên students 
# output mong muốn là api trả về sinh viên có trạng thái đang học nếu không thì in tbao không có sinh viên đang học
# điệu kiện để xác định sinh viên đang học là status = active
#  các bước xử lí api get/students/active
# b1 khởi tạo fastapi
# b2 tạo danh sách
# b3 tạo endpoint
# b4 duyệt danh sách và lấy về sinh viên có status = active
# b5 nếu rỗng trả về không có sinh viên đang học'

from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "An", "status": "active"},
    {"id": 2, "name": "Binh", "status": "inactive"},
    {"id": 3, "name": "Cuong", "status": "active"},
    {"id": 4, "name": "Dung", "status": "pending"}
]

@app.get("/students/active")
def get_student_active():
    if students == []:
        return {
            "Message":"Danh sách sinh viên rỗng",
            "data":[]
        }
    active_student = []
    for item in students:
        if item['status'] == 'active':
            active_student.append(item)
    return {
        "Message":"Danh sách sinh viên đang học",
        "data":active_student
    }