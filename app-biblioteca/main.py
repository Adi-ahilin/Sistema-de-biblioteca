#se importan las clases 
from material import Material
from libro import Libro
from periodico import Periodico
from revista import Revista
from biblioteca import Biblioteca

def main():
    #se crea biblioteca
    biblioteca = Biblioteca()
    
    #se crean las instancias correspondientes
    mi_libro = Libro("Papelucho", "Marcale Paz",5000, 80)
    mi_revista = Revista("Almanaque", "La tercera", 3000,"segunda edición" )
    mi_periodico = Periodico("El mercurio","Juan", 1000, "05-09-2025" )
    
    #Se modifica el precio
    mi_periodico.set_precio(12000)
    
    #Se agrgan los materiales a la lista 
    biblioteca.agregar_material(mi_libro)
    biblioteca.agregar_material(mi_revista)
    biblioteca.agregar_material(mi_periodico)
    
    
    #Se muestra el catalogo
    biblioteca.mostrar_catalogo()
    
if __name__ == "__main__":
    main()



