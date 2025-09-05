# Se crear la clase base Material con: atributos: título, autor y __precio (atributo encapsulado).
class Material:
    def __init__(self,titulo,autor,precio):
        self.titulo = titulo
        self.autor = autor
        self.__precio = precio
    #Acá ocurre el encamsulamiento
    def get_precio(self):
        return self.__precio
    # Acá se comprueba que el el precio se modificque de manera controlada
    def set_precio(self, nuevo_precio):
        if  nuevo_precio > 0:
            self.precio = nuevo_precio
        else: print(f"El precio debe ser mayor a 0")
     #Acá ocurre el polimorfismo   
    def descripcion(self):
        return f"Material: Título {self.titulo}, Autor {self.autor} "


