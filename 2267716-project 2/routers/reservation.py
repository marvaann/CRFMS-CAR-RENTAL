from fastapi import APIRouter
from dto.reservation_dto import CreateReservationRequest, CreateReservationResponse
from services.reservation_service import ReservationService

router = APIRouter(prefix="/reservations", tags=["reservations"])
svc = ReservationService()

@router.post("", response_model=CreateReservationResponse, status_code=201)
async def create_reservation(req: CreateReservationRequest):
    return await svc.create_reservation(req)
