from fastapi import APIRouter, status, Request
from Services.users_service import UsersService

_service = UsersService()

router = APIRouter()

@router.get("")
async def listar_usuarios():
    return _service.listar_usuarios()
 
@router.post("", status_code=status.HTTP_201_CREATED)
async def crear_usuario(request: Request):
    data = await request.json()
    for usuario in data:
        _service.crear_usuario(usuario)
    return

@router.get("/{id}")
def obtener_usuario(id):
    return _service.obtener_usuario(int(id))

@router.put("/{id}")
async def actualizar_usuario(id, request: Request):
    data = await request.json()

    return _service.actualizar_usuario(int(id), data)
    

@router.get("/{id}/gustos-musicales")
def listar_gustos(id):
    return _service.listar_gustos(int(id))

@router.post("/{id}/gustos-musicales")
async def agregar_gustos(id, request: Request):
    data = await request.json()

    return _service.agregar_gustos(int(id), data)

@router.get("/{id}/amigos")
def listaAmigos(id):
    return _service.listaAmigos(int(id))

@router.get("/{id}/amigos-pendientes")
def solicitudesEnviadas(id):
    return _service.solicitudesEnviadas(int(id))

@router.get("/{id}/solicitudes-de-amistad")
def solicitudesRecibidas(id):
    return _service.solicitudesRecibidas(int(id))

@router.get("/{id}/falsos-amigos")
def listaFalsosAmigos(id):
    return _service.listaFalsosAmigos(int(id))

@router.get("/spammers/{jijo}")
def spammers(jijo):
    return _service.spammers(jijo)

@router.get("/callados/{jijo}")
def callados(jijo):
    return _service.callados(jijo)

@router.get("/rechazados/{jijo}")
def rechazados(jijo):
    return _service.rechazados(jijo)

