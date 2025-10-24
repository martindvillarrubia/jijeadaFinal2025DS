import datetime

class userStats:

    def cantidadUsuariosPorGustoMusical(repo,genero):
        res = 0
        for id in repo:
            if genero in repo[id].gustos_musicales: res += 1
        return res  
    
    def cantidadUsuariosPorProvincia(repo,jijo):
            res = 0
            for id in repo:
                if jijo == repo[id].provincia: res += 1
            return res  
    
    def cantidadUsuariosPorLocalidad(repo,jijo):
            res = 0
            for id in repo:
                if jijo == repo[id].localidad: res += 1
            return res  
    
    def cantidadUsuariosPorEdad(repo,jijo):
            current_date = datetime.now()
            filtered_users = []
            
            for user in repo:
                dob = datetime.strptime(user['dob'], '%Y-%m-%d')
                age = current_date.year - dob.year - ((current_date.month, current_date.day) < (dob.month, dob.day))
                if age > jijo:
                    filtered_users.append(user)
                    
            return filtered_users 