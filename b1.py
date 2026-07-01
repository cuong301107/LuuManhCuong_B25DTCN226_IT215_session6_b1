from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
app = FastAPI()

courses = [
    {"id": 1, "code": "PY101", "name": "Python Basic", "duration": 30, "fee": 3000000},
    {"id": 2, "code": "API101", "name": "FastAPI Basic", "duration": 24, "fee": 2500000},
    {"id": 3, "code": "JV101", "name": "Java Basic", "duration": 40, "fee": 4000000}
]

class Course(BaseModel):
    id: int
    code: str
    name: str = Field(min_length= 1)
    duration: int = Field(gt = 0)
    fee: float = Field(gt = 0)

@app.post("/courses")
def add_course(new: Course):
    for c in courses:
        if c["code"] == new.code:
            raise HTTPException(status_code=400, detail="Code trùng")
    courses.append(new.dict())
    return new


@app.get("/courses")
def get_courses(keyword: str = None, min_fee: int = None, max_fee: int = None):
    result = courses
    
    if keyword:
        k = keyword.lower()
        result = [c for c in result if k in c["name"].lower() or k in c["code"].lower()]
    if min_fee is not None:
        result = [c for c in result if c["fee"] >= min_fee]
    if max_fee is not None:
        result = [c for c in result if c["fee"] <= max_fee]
    return result


@app.get("/courses/{course_id}")
def get_course(course_id: int):
    for c in courses:
        if c["id"] == course_id:
            return c
    raise HTTPException(status_code=404, detail="Course not found")


@app.put("/courses/{course_id}")
def update_course(course_id: int, data: Course):
    for i, c in enumerate(courses):
        if c["id"] == course_id:
            for other in courses:
                if other["code"] == data.code and other["id"] != course_id:
                    raise HTTPException(status_code=400, detail="Code trùng")
            courses[i] = data.dict()
            return data
    raise HTTPException(status_code=404, detail="Course not found")


@app.delete("/courses/{course_id}")
def delete_course(course_id: int):
    for c in courses:
        if c["id"] == course_id:
            courses.remove(c)
            return {"message": "Đã xóa"}
    raise HTTPException(status_code=404, detail="Course not found")
    

# lấy danh sách
@app.get('/courses')
def render():
    return{"data": courses}
        