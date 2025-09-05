from material import Material
# Se crea la clase Libro
class Libro(Material):
    def __init__(self, titulo, autor, precio, paginas):
        super().__init__(titulo, autor, precio)
        self.paginas = paginas
        #En este metodo se ocurre el polimorfismo
    def descripcion(self):
        return f"Libro Nombre: {self.titulo}, autor: {self.autor}, número de paginas{self.paginas}"
        
