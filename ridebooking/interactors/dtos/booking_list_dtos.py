from dataclasses import dataclass,field
from datetime import datetime
from typing import Optional, List

from ridebooking.interactors.dtos.user_dto import UserDTO

# @dataclass
# class BookingItemDTO:
#     def __init__(self,id:int,ride_id:int,passenger_user:UserDTO,seats_booked:int,status:str,booked_at:datetime,cancelled_at:Optional[datetime],cancellation_reason:Optional[str]):
#         self.id=id
#         self.ride_id=ride_id
#         self.passenger_user=passenger_user
#         self.seats_booked=seats_booked
#         self.status=status
#         self.booked_at=booked_at
#         self.cancelled_at=cancelled_at
#         self.cancellation_reason=cancellation_reason

@dataclass
class BookingItemDTO:
    id: int
    ride_id: int
    passenger_user: UserDTO
    seats_booked: int
    status: str
    booked_at: datetime
    cancelled_at: Optional[datetime]
    cancellation_reason: Optional[str]


@dataclass
class GroupedBookingsDTO:
    pending:  List[BookingItemDTO] = field(default_factory=list)
    confirmed: List[BookingItemDTO] = field(default_factory=list)
    cancelled: List[BookingItemDTO] = field(default_factory=list)
    declined:  List[BookingItemDTO] = field(default_factory=list)




