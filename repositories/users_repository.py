from entities.user import Usuario
from entities.post import Post
from datetime import datetime, timedelta, date
from collections import defaultdict

class UsersRepository:
    def __init__(self):
        self._usuarios = {}  # Un solo diccionario que almacena usuarios por ID
        self._next_id = 1
        self._posts = []

    def next_id(self):
        current_id = self._next_id
        self._next_id += 1
        
        return current_id

    def listar_usuarios(self):
        return list(self._usuarios.values())

    def obtener(self, id_):
        return self._usuarios.get(id_)

    def obtener_por_email(self, email):
        # Buscar en todos los usuarios por email
        for usuario in self._usuarios.values():
            if usuario.email == email:
                return usuario
                
        return None

    def actualizar(self, usuario):
        # Actualizar el usuario en el diccionario
        self._usuarios[usuario.id] = usuario
        return usuario

    def guardar(self, usuario):
        # Guardar el usuario en el diccionario
        self._usuarios[usuario.id] = usuario
        return usuario
    
    def obtenerPost(self, jijo):
        return self._posts.get(jijo)
    
    def agregarPost(self, id,post):
        if (self.obtener(id).posteosEnElDia() < 5):
            nuevoPost = Post(post.titulo, post.cuerpo, post.likes, post.comentarios, id)
            self._posts.append(nuevoPost)
            #titulo : str, cuerpo : str,likes : list[int], comentarios : list[(int,str)], idAutor : int
        
    def obtenerPostsPorUsuario(self, id):
        response = []
        for post in self._posts:
            if post.idAutor == id:
                response.append(post)
        return response

    def obtenerUsuariosActivos(self):
        response = []
        for usuario in self._usuarios:
            if usuario.posteosEnElDia() > 3:
                response.append(usuario)
        return response
    
    def obtenerUsuariosInactivos(self):
        response = []
        for usuario in self._usuarios:
            if self.esUsuarioInactivo(usuario.id):
                response.append(usuario)
        return response
    
    def esUsuarioInactivo(self, id, date_key='date'):
        postsUsuario = self.obtenerPostsPorUsuario(id)
        
        if not postsUsuario:
            return True 
        
        fechaHoy = datetime.now()
        fechaInactivo = fechaHoy - timedelta(weeks=4)

        postsRecientes = [p for p in postsUsuario if p[date_key] >= fechaInactivo]
        
        if not postsRecientes:
            return True
        
        postsRecientes.sort(key=lambda p: p[date_key])
        
        week_counts = defaultdict(int)
        for post in postsRecientes:
            dt = post[date_key]
            diasFaltantes = dt.weekday()
            monday = dt - timedelta(days=diasFaltantes)
            week_counts[monday] += 1
        
        return all(count <= 1 for count in week_counts.values())
    
    def obtenerUsuariosPesados(self):
        response = []
        for usuario in self._usuarios:
            if self.esUsuarioPesado(usuario.id):
                response.append(usuario)
        return response
    
    def esUsuarioPesado(self, id):
        postsUsuario = self.obtenerPostsPorUsuario(id)
        
        if not postsUsuario:
            return False
        
        postsPesados = 0

        for post in postsUsuario:
            if post.cuerpo.length >= 270:
                postsPesados =+ 1
        
        return (postsPesados / postsUsuario.length) >= 0.7

    def likearPost(self, idPost, idUsuario):
        if idUsuario not in self._posts[idPost].likes:
            self._posts[idPost].likes.append(idUsuario)
            return True
        else:
            return False
        
    def obtenerLikesDelPost(self, jijo):
        try:
            jijeada = self._posts[jijo].likes
            return jijeada
        except IndexError:
            return None

    def comentarPost(self, idPost, idUsuario, comentario):
        try:
            jijeada = self._posts[idPost]
        except IndexError:
            return {"msg": "post does not exist"}
        
        try:
            jijolines = self._usuarios[idUsuario]
        except IndexError:
            return {"msg": "user does not exist"}
                
        self._posts[idPost].comentarios.append({"idUsuario" : idUsuario, "comentario": comentario})

    def obtenerComentariosDePost(self, idPost):
        try:
            jijeada = self._posts[idPost]
        except IndexError:
            return {"msg": "post does not exist"}
        return jijeada.comentarios        
    
    def postMasLikeado(self, fecha):
        postsDelDía = []
        for post in self._posts:
            if fecha == date(post.fecha):
                postsDelDía.append(post)
        if not postsDelDía:
            return None
        postMasLikeado = postsDelDía[0]
        for post in postMasLikeado:
            if len(post.likes) > len(postMasLikeado.likes):
                postMasLikeado = post
        return postMasLikeado
    
    def postMasComentado(self, fecha):
        postsDelDía = []
        for post in self._posts:
            if fecha == date(post.fecha):
                postsDelDía.append(post)
        if not postsDelDía:
            return None
        postMasComentado = postsDelDía[0]
        for post in postMasComentado:
            if len(post.comentarios) > len(postMasComentado.comentarios):
                postMasComentado = post
        return postMasComentado

    def postsConMasLikesQue(self, jijo):
        postsOutput = []
        for post in self._posts:
            if len(post.likes) > jijo:
                postsOutput.append(post)
        return postsOutput

    def postsConMasComentariosQue(self, jijo):
            postsOutput = []
            for post in self._posts:
                if len(post.comentarios) > jijo:
                    postsOutput.append(post)
            return postsOutput


