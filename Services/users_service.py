from repositories.users_repository import UsersRepository
from entities.user import Usuario
from fastapi import HTTPException
from Services.user_stats_service import userStats
from Services.user_posts_service import userPosts

_repo = UsersRepository()
stats = userStats()

class UsersService:
    def crear_usuario(self, data):

        # Verificar si el email ya existe
        email = data.get("email", "").lower()
        if self.existe_email(email):
            raise HTTPException(status_code=409, detail="El email ya existe")
    
        biografia = data.get("biografia").strip()
        if len(biografia) > 500:
            raise HTTPException(status_code=400, detail="La biografía no puede tener más de 500 caracteres")

        # Crear instancia de Usuario
        usuario = Usuario(
            id=_repo.next_id(),
            nombre=data.get("nombre", "").strip(),
            apellido=data.get("apellido", "").strip(),
            email=email,
            fecha_nacimiento=str(data.get("fecha_nacimiento", "")),
            biografia=biografia,
            provincia=data.get("provincia", "").strip(),
            localidad=data.get("localidad", "").strip(),
            gustos_musicales=data.get("gustos_musicales", []) or []
        )

        # Guardar en el repositorio
        usuario_guardado = _repo.guardar(usuario)

        return usuario_guardado
    

    def existe_email(self, email: str) -> bool:
        return _repo.obtener_por_email(email) is not None


    def listar_usuarios(self):
        return _repo.listar_usuarios()


    def obtener_usuario(self, id):
        usuario = _repo.obtener(id)
    
        if not usuario:
            raise HTTPException(status_code=404, detail="Usuario no encontrado")
            
        return usuario


    def actualizar_usuario(self, id, data):

        usuario = self.obtener_usuario(id)

        biografia = data.get("biografia").strip()
        if len(biografia) > 500:
            raise HTTPException(status_code=400, detail="La biografía no puede tener más de 500 caracteres")
            
        usuario.biografia = biografia if biografia else usuario.biografia
        usuario.email = data.get("email").strip().lower() if data.get("email") else usuario.email
        usuario.fecha_nacimiento = data.get("fecha_nacimiento").strip() if data.get("fecha_nacimiento") else usuario.fecha_nacimiento
        usuario.provincia = data.get("provincia").strip() if data.get("provincia") else usuario.provincia
        usuario.localidad = data.get("localidad").strip() if data.get("localidad") else usuario.localidad
        usuario.gustos_musicales = data.get("gustos_musicales") if data.get("gustos_musicales") else usuario.gustos_musicales
        usuario.nombre = data.get("nombre").strip() if data.get("nombre") else usuario.nombre
        usuario.apellido = data.get("apellido").strip() if data.get("apellido") else usuario.apellido

        return _repo.actualizar(usuario)


    def agregar_gustos(self, id, data):
        usuario = self.obtener_usuario(id)

        gustos = data.get("gustos_musicales")
        gustos_normalizados = [str(gusto).strip().lower() for gusto in gustos]

        usuario.agregar_gustos(gustos_normalizados)
        
        return _repo.actualizar(usuario)


    def listar_gustos(self, id):
        usuario = self.obtener_usuario(id)
        
        return usuario.gustos_musicales
    
    def contarUsuarioPorGusto(self, gusto):
        return userStats.cantidadUsuariosPorGustoMusical(_repo._usuarios, gusto)
    
    def contarUsuarioPorProvincia(self, jijo):
        return userStats.cantidadUsuariosPorProvincia(_repo._usuarios, jijo)
    
    def contarUsuarioPorLocalidad(self, jijo):
        return userStats.cantidadUsuariosPorLocalidad(_repo._usuarios, jijo)
    
    def contarUsuarioPorEdad(self, jijo):
        return userStats.cantidadUsuariosPorEdad(_repo._usuarios, jijo)
    
    def enviarSolicitud(self, idE, idR):
        usuarioE = _repo.obtener(idE)
        usuarioR = _repo.obtener(idR)
        usuarioE.solicitudes_salientes.append(idR)
        usuarioR.solicitudes_entrantes.append(idE)

    def aceptarSolicitud(self, idE, idR):
        usuarioE = _repo.obtener(idE)
        usuarioR = _repo.obtener(idR)
        print(usuarioE)
        print(usuarioR)
        if idE in usuarioR.solicitudes_entrantes:
            usuarioR.solicitudes_entrantes.pop(usuarioR.solicitudes_entrantes.index(idE))
            usuarioE.solicitudes_salientes.pop(usuarioE.solicitudes_salientes.index(idR))
            usuarioR.amigos.append(idE)
            usuarioE.amigos.append(idR)

    def rechazarSolicitud(self, idE, idR):
        usuarioE = _repo.obtener(idE)
        usuarioR = _repo.obtener(idR)
        if idE in usuarioR.solicitudes_entrantes:
            usuarioR.solicitudes_entrantes.pop(usuarioR.solicitudes_entrantes.index(idE))
            usuarioE.solicitudes_salientes.pop(usuarioE.solicitudes_salientes.index(idR))
            usuarioR.amigos_falsos.append(idE)
            usuarioE.amigos_falsos.append(idR)
            
    def listaAmigos(self, id):
        return _repo.obtener(id).amigos
    
    def solicitudesEnviadas(self, id):
        return _repo.obtener(id).solicitudes_salientes
    
    def solicitudesRecibidas(self, id):
        return _repo.obtener(id).solicitudes_entrantes
    
    def listaFalsosAmigos(self, id):
        return _repo.obtener(id).amigos_falsos
    
    def rechazados(self,umbral):
        res = []
        for usuario in _repo._usuarios:
            if len(_repo.obtener(usuario).amigos_falsos) > umbral:
              res.append({"id" : usuario, "rechazos" : len(_repo.obtener(usuario).amigos_falsos)})
        return res  

    def spammers(self, umbral):
        res = []
        for usuario in _repo._usuarios:
            if len(_repo.obtener(usuario).solicitudes_salientes) >= 1:
                res.append({"id" : usuario, "solicitudes_enviadas" : len(_repo.obtener(usuario).solicitudes_salientes)})
        return res

    def callados(self, umbral):
        res = []
        for usuario in _repo._usuarios:
            if len(_repo.obtener(usuario).amigos) < umbral:
                res.append({"id" : usuario})
        return res

