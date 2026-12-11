
from datetime import date
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, EmailStr

router = APIRouter()


# Define the appointment request structure
class AppointmentRequest(BaseModel):
    customer_name: str
    email: EmailStr
    appointment_date: date
    appointment_time: str


# Temporary storage for appointments
appointments = []


# Book an appointment
@router.post("/appointments")

def book_appointment(request: AppointmentRequest):
    print("CURRENT APPOINTMENTS:", appointments)
    # Check whether the slot is already booked
    for appointment in appointments:
        if (
            appointment["appointment_date"] == request.appointment_date
            and appointment["appointment_time"] == request.appointment_time
        ):
            raise HTTPException(
                status_code=409,
                detail="This appointment slot is already booked"
            )

    new_appointment = {
        "id": len(appointments) + 1,
        "customer_name": request.customer_name,
        "email": request.email,
        "appointment_date": request.appointment_date,
        "appointment_time": request.appointment_time,
        "status": "confirmed"
    }

    appointments.append(new_appointment)

    return new_appointment
