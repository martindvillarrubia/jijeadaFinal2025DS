import datetime 

class Post:
    def __init__(self,titulo : str, cuerpo : str,likes : list[int], idAutor : int):
        self.titulo = titulo
        self.cuerpo = cuerpo
        self.likes = likes
        self.idAutor = idAutor
        self.fecha = datetime.today()
        self.likes = []
        self.comentarios = []