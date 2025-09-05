from material import Material
# Se crea la clase periodico con el atributo adicional
class Periodico(Material):
    def __init__(self, titulo, autor, precio, fecha_publicacion):
        super().__init__(titulo, autor, precio)
        self.fecha_publucacion = fecha_publicacion
         #En este metodo se ocurre el polimorfismo
    def descripcion(self):
        return f"Periodico Nombre:{self.titulo}, autor: {self.autor}, fecha de publicación {self.fecha_publucacion} "
        
