# Se crea la clase biblioteca
class Biblioteca:
    def __init__(self):
        # Se crea la lista que almacena los materiales.
        self.materiales = [] 
        
    def agregar_material(self, material):
        self.materiales.append(material)
        #Este metodo muestra el catalogo recorre la lista y muestra la descripción
    def mostrar_catalogo(self):
        total = 0
        print("-------Catalogo Biblioteca -------")
        
        for material in self.materiales:
            print(f"Descripción: {material.descripcion()} | Precio: {material.get_precio():,.0f}")
            total += material.get_precio()
    
        print(f"Valor total de catálogo: {total:,.0f}")
            
            
