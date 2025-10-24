from Services.users_service import UsersService
from fastapi import APIRouter, status, Request, Response
from repositories.users_repository import UsersRepository

# _userServices = UsersService()
router = APIRouter()
_repo = UsersRepository()

@router.post("/{id}")
async def agregarPost(request: Request,id : int):
    data = await request.json()
    if data.cuerpo.length > 300:
        return {"meg":"Límite de caracteres excedido."}
    return _repo.agregarPost(id, data)

@router.get("/{jijo}")
async def obtenerPost(request: Request, jijo: int):
    return _repo.obtenerPost(jijo)

@router.get("/")
async def obtenerPostsPorUsuario(usuario):
    if usuario is not None:
        _repo.obtenerPostsPorUsuario(usuario)

@router.get("/usuarios-activos")
async def obtenerUsuariosActivos():
    return _repo.obtenerUsuariosActivos()

@router.get("/usuarios-inactivos")
async def obtenerUsuariosInactivos():
    return _repo.obtenerUsuariosInactivos()


@router.get("/usuarios-pesados")
async def obtenerUsuariosPesados():
    return _repo.obtenerUsuariosPesados()

@router.post("/{id}/like")
async def likearPost(id, request : Request, response : Response):
    data = await request.json()
    if _repo.likearPost(id, data.idUsuario):
        return {"mes": "success"}
    else:
        return {"mes": "failed"}

@router.get("/{id}/likes")
async def obtenerLikesDelPost(id):
    jijo = _repo.obtenerLikesDelPost(id)
    if jijo:
        return jijo
    else:
        return {"mes": "post does not exist"}
    
@router.post("/{id}/comentarios")
async def comentarPost(id, request : Request):
    data = await request.json()
    return _repo.comentarPost(id, data.idUsuario, data.comentario)

@router.get("/{id}/comentarios")
async def obtenerComentariosDePost(id):
    return _repo.obtenerComentariosDePost(id)

@router.get("/postMasLikeado")
async def postMasLikeado(request : Request):
    data = await request.json()
    return _repo.postMasLikeado(data.fecha)

@router.get("/postMasComentado")
async def postMasComentado(request : Request):
    data = await request.json()
    return _repo.postMasComentado(data.fecha)

@router.get("/postsConMasLikesQue/{jijo}")
async def postsConMasLikesQue(jijo):
    return _repo.postsConMasLikesQue(jijo)

@router.get("/postsConMasComentariosQue/{jijo}")
async def postsConMasComentariosQue(jijo):
    return _repo.postsConMasComentariosQue(jijo)