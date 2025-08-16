from typing import List, Dict, Any
from django.http import JsonResponse, HttpResponse
from ridebooking.interactors.dtos.vehicle_dtos import VehicleDetailDTO, UserVehicleDetailDTO
from ridebooking.interactors.presenter_interfaces.vehicle_presenter_interface import VehiclePresenterInterface

class VehiclePresenter(VehiclePresenterInterface):
    def present_vehicles(self,vehicles:List[VehicleDetailDTO]) ->HttpResponse:
        payload: List[Dict[str,Any]]=[
            {
                "id":v.id,
                "name":v.name,
                "category":v.category,
                "car_type": v.car_type
            }
            for v in vehicles
        ]

        return JsonResponse(payload,safe=False,status=200)

    def present_vehicle_created(self,vehicle:VehicleDetailDTO) ->HttpResponse:
        body={
            "id":vehicle.id,
            "name":vehicle.name,
            "category":vehicle.category,
            "car_type":vehicle.car_type,
        }
        return JsonResponse(body,safe=False,status=200)

    def present_user_vehicles(self, items: List[UserVehicleDetailDTO]) -> HttpResponse:
        payload:List[Dict[str,Any]]=[]
        for uv in items:
            v = uv.vehicle_details
            payload.append({
                "id": uv.id,
                "vehicle_number": uv.vehicle_number,
                "vehicle_details": {
                    "id": v.id,
                    "name": v.name,
                    "category": v.category,
                    "car_type": v.car_type,
                }
            })
        return JsonResponse(payload, safe=False, status=200)

    def present_user_vehicle_created(self, item: UserVehicleDetailDTO) -> HttpResponse:
        v = item.vehicle_details
        body = {
            "id": item.id,
            "vehicle_number": item.vehicle_number,
            "vehicle_details": {
                "id": v.id,
                "name": v.name,
                "category": v.category,
                "car_type": v.car_type,
            },

        }
        print(body,"ggvggv-------------------------------------------------jhvv ")
        return JsonResponse(body, status=201)

    def present_invalid_input(self,message:str) ->HttpResponse:
        return JsonResponse(
            {"success":False,"error":{"code":400,"message":message,"details":None}},
            status=400,
        )
