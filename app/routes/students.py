from fastapi import APIRouter
from app.schemas.schemas import Student
from fastapi import HTTPException
from fastapi import Header
from fastapi import Depends
from app.routes.auth import verify_session

from pymongo import ReturnDocument
from pymongo.errors import PyMongoError

from app.database import (student_collection, counters_collection )

router = APIRouter(tags=["Students"], prefix="/api", dependencies=[Depends(verify_session)])

def _not_found_response(student_id):
    return {
        "message": f"No student found with ID {student_id}"
    }

def get_next_student_id():

    counter = counters_collection.find_one_and_update(
        {"_id": "student_id"},
        {"$inc": {"sequence_value": 1}},
        upsert=True,
        return_document=ReturnDocument.AFTER
    )

    return counter["sequence_value"]


@router.post("/students", summary="Add a new student", description="Adds a new student to the database.")
def add_students(student:Student):

    student_dict = student.model_dump()
    student_dict["student_id"] = get_next_student_id()

    try:
        student_collection.insert_one(student_dict)

        return {
            "message": f"Student '{student.name}' has been added successfully.",
            "student_id": student_dict["student_id"]
        }

    except PyMongoError as exc:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to add student: {exc}"
        ) from exc


@router.get("/students", summary="Retrieve all students")
def get_students(session = Depends(verify_session)):

    students = list(
        student_collection.find({}, {"_id": 0})
    )

    return students


@router.get("/student/{student_id}", summary="Retrieve a specific student")
def get_student(student_id:int):
    student = student_collection.find_one(
        {"student_id":student_id},
        {"_id":0}
    )
    if student:
        return {
            "message": f"Student record retrieved successfully for ID {student_id}",
            "data": student
        }

    return _not_found_response(student_id)


@router.put("/students/{student_id}", summary="Update a specific student")
def update_student(student_id:int, student:Student):

    existing_student = student_collection.find_one(
        {"student_id": student_id},
        {"_id": 0}
    )

    if not existing_student:
        return _not_found_response(student_id)

    updated_data = student.model_dump()

    result = student_collection.update_one(
        {"student_id":student_id},
        {"$set":updated_data}
    )
    if result.modified_count > 0:
        return {"message": f"Student '{student.name}' updated successfully"}

    return {"message": f"No updates were made for student ID {student_id}"}


@router.delete("/student/{student_id}", summary="Delete a specific student")    
def delete_student(student_id:int):

    student = student_collection.find_one({"student_id": student_id})

    if student:
        student_collection.delete_one({"student_id": student_id})

        return {
        "message": f"Student '{student['name']}' deleted successfully."
        }

    return _not_found_response(student_id)
