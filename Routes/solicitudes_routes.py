from fastapi import APIRouter, status, Request
from Services.users_service import UsersService

_userServices = UsersService()
router = APIRouter()

@router.post("/")
async def enviar_solicitud(request: Request):
    data = await request.json()
    idR = int(data["idR"])
    idE = int(data["idE"])
    return _userServices.enviarSolicitud(idE,idR)

@router.put("/{id}")
async def responder_solicitud(id, request: Request):
    data = await request.json()
    accion = str(data["accion"])
    idE = int(data["idE"])
    if accion == "aceptar":
        return _userServices.aceptarSolicitud(idE, int(id))
    elif accion == "rechazar":
        return _userServices.rechazarSolicitud(idE, int(id))