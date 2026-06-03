from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import json

app = FastAPI()

# 데이터 모델 정의
class Course(BaseModel):
    course_name: str
    year: str
    semester: str
    grade: str

# GET /courses — 전체 수강기록 반환
@app.get("/courses")
def get_courses():
    try:
        with open("courses.json", "r", encoding="utf-8") as f:
            data = json.load(f)
        return data
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# POST /courses — 새 과목 추가
@app.post("/courses")
def add_courses(course: Course):
    try:
        with open("courses.json", "r", encoding="utf-8") as f:
            data = json.load(f)

        data.append(course.dict())

        with open("courses.json", "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

        return {"message": "과목이 추가되었습니다.", "course": course}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))