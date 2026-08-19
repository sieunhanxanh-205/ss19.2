from fastapi import HTTPException
from models import Clinic, Doctor, License
from schemas import ClinicCreate, DoctorUpdate
from sqlalchemy.orm import Session


def create_clinic_service(db: Session, data: ClinicCreate):
    try:
        new_clinic = Clinic(**data.model_dump())
        db.add(new_clinic)
        db.commit()
        db.refresh(new_clinic)
        return new_clinic
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=500, detail=f"Lỗi khi tạo phòng khám: {str(e)}"
        )


def get_clinic_detail_service(db: Session, clinic_id: int):
    clinic = db.query(Clinic).filter(Clinic.id == clinic_id).first()
    if not clinic:
        raise HTTPException(status_code=404, detail="Phòng khám không tồn tại")
    return clinic


def update_doctor_service(db: Session, doctor_id: int, data: DoctorUpdate):
    doctor = db.query(Doctor).filter(Doctor.id == doctor_id).first()
    if not doctor:
        raise HTTPException(status_code=404, detail="Bác sĩ không tồn tại")

    try:
        update_data = data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(doctor, key, value)

        db.commit()
        db.refresh(doctor)
        return doctor
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=500, detail=f"Lỗi khi cập nhật thông tin bác sĩ: {str(e)}"
        )


def delete_license_service(db: Session, license_id: int):
    license_obj = db.query(License).filter(License.id == license_id).first()
    if not license_obj:
        raise HTTPException(
            status_code=404, detail="Chứng chỉ hành nghề không tồn tại"
        )

    try:
        db.delete(license_obj)
        db.commit()
        return {"message": "Xóa chứng chỉ hành nghề thành công"}
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=500, detail=f"Lỗi khi xóa chứng chỉ hành nghề: {str(e)}"
        )