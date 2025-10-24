from fastapi import APIRouter, status, Request
from Services.users_service import UsersService
from Services.user_stats_service import userStats

_stats = userStats()
_userServices = UsersService()
router = APIRouter()

@router.get("/gusto-musical/{genero}")
async def buscar_por_gusto_musical(genero: str):
    return _userServices.contarUsuarioPorGusto(genero)


@router.get("/provincia/{jijo}")
async def buscar_por_provincia(jijo: str):
    return _userServices.contarUsuarioPorProvincia(jijo)

@router.get("/localidad/{jijo}")
async def buscar_por_localidad(jijo: str):
    return _userServices.contarUsuarioPorLocalidad(jijo)

@router.get("/edad/{jijo}")
async def buscar_por_edad(jijo):
    return _userServices.contarUsuarioPorEdad(jijo)