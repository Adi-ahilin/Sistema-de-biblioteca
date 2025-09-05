from material import Material
# Se crea la clase revista con el atributo adicional
class Revista(Material):
    def __init__(self, titulo, autor, precio, edicion):
        super().__init__(titulo, autor, precio)
        self.edicion = edicion
         #En este metodo se ocurre el polimorfismo
    def descripcion(self):
        return f"Revista Nombre: {self.titulo}, autor: {self.autor}, edicion: {self.edicion} "
        
