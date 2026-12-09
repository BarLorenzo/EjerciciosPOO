'''
Primero definimos la clase base (material)

Posteriormente el resto de clases de las que hereda (libro, revista)

A continuación libroDigital que hereda de libro y luego clases auxiliares como usuario y la propia biblioteca
'''

class material():
    def __init__(self, codigo, titulo, anio):
        if codigo.strip():
            self.codigo = codigo
        else:
            raise ValueError("El codigo no puede estar vacio")

        if titulo.strip():
            self.titulo = titulo
        else:    
            raise ValueError("El codigo no puede estar vacio")

        if anio <= 0:
            raise ValueError("El año tiene que ser mayor que 0")
        else:
            self.anio = anio

        self.disponible = True

    def descripcion(self):
        return ( f"Codigo: {self.codigo}; Título: {self.titulo}; Año: {self.anio}" )


class libro(material):
    def __init__(self, codigo, titulo, anio, autor, isbn):
        super().__init__(codigo, titulo, anio)
        if autor.strip():
            self.autor = autor
        else:
            raise ValueError ("El Autor no puede estar vacio")

        if len(isbn) < 13:
            raise ValueError ("El isbn tiene que tener 24 nuemeros")
        else:
            self.isbn = isbn

    def descripcion(self):
        base = super().descripcion()
        return (f"{base}; Autor: {self.autor}; ISBN: {self.isbn}")


class revista(material):
    def __init__(self, codigo, titulo, anio, numero, periodicidad):
        super().__init__(codigo, titulo, anio)
        if numero < 1:
            raise ValueError("El numero de revista no puede ser 0 o menor de 0")
        else:
            self.numero = numero

        if periodicidad.strip():
            self.periodicidad = periodicidad
        else:
            raise ValueError("El campo no puede estar vacio")

    def descripcion(self):
        base = super().descripcion()
        return (f"{base}; Numero: {self.numero}; Periodicidad: {self.periodicidad}")


class libroDigital(libro):
    def __init__(self, codigo, titulo, anio, autor, isbn, formato, tamano_mb):
        super().__init__(codigo, titulo, anio, autor, isbn)
        if formato.strip():
            self.formato = formato
        else:
            raise ValueError("El campo no puede estar vacio")

        if tamano_mb <= 0:
            raise ValueError("El tamaño no puede ser menor a 0 mb")
        else:
            self.tamano_mb = tamano_mb


    def descripcion(self):
        base = super().descripcion()
        return (f"{base}; Formato: {self.formato}; Tamaño: {self.tamano_mb}")


class usuario():
    def __init__(self, nombre):
        if nombre.strip():
            self.nombre = nombre
        else:
            raise ValueError("El nombre no puede estar vacio")

        self.materiales_prestados = []  

    def mostrar_prestamos(self):
        if len(self.materiales_prestados) == 0:
            print("El usuario", self.nombre, "no tiene materiales prestados")
        else:
            print("Prestamos de", self.nombre, ":")
            for mat in self.materiales_prestados:
                print("  -", mat.descripcion())


class biblioteca():
    def __init__(self, nombre):
        if nombre.strip():
            self.nombre = nombre
        else:
            raise ValueError("El nombre no puede estar vacio")

        self.materiales = []   

    def agregar_material(self, mat):
        self.materiales.append(mat)

    def buscar_material(self, codigo):
        for mat in self.materiales:
            if mat.codigo == codigo:
                return mat
        return None

    def prestar(self, user, codigo):
        mat = self.buscar_material(codigo)
        if mat is None:
            print("No existe ningun material con el codigo", codigo)
            return False

        if mat.disponible == False:
            print("El material", mat.titulo, "no esta disponible")
            return False

        mat.disponible = False
        user.materiales_prestados.append(mat)
        print("Material", mat.titulo, "prestado a", user.nombre)
        return True

    def devolver(self, user, codigo):
        mat = self.buscar_material(codigo)
        if mat is None:
            print("No existe ningun material con el codigo", codigo)
            return False

        if mat not in user.materiales_prestados:
            print(user.nombre, "no tiene prestado el material", mat.titulo)
            return False

        mat.disponible = True
        user.materiales_prestados.remove(mat)
        print("Material", mat.titulo, "devuelto por", user.nombre)
        return True

    def listar_materiales(self):
        print("Materiales de la biblioteca", self.nombre, ":")
        for mat in self.materiales:
            if mat.disponible:
                estado = "disponible"
            else:
                estado = "prestado"
            print(mat.descripcion(), "; Estado:", estado)

    def buscar_por_titulo(self, texto):
        resultado = []
        for mat in self.materiales:
            if texto.lower() in mat.titulo.lower():
                resultado.append(mat)
        return resultado


'''A continuación el programa principal donde se hacen todas las pruebas y se comprueba el funcionamiento de las clases'''
bib = biblioteca("Biblioteca FP Venancio Blanco")

m1 = libro("L001", "Cien años de soledad", 1967, "Gabriel García Márquez", "9788437604947")
m2 = revista("R001", "National Geographic", 2023, 12, "Mensual")
m3 = libroDigital("D001", "1984", 1949, "George Orwell", "9780451524935", "PDF", 2.5)

bib.agregar_material(m1)
bib.agregar_material(m2)
bib.agregar_material(m3)

ana = usuario("Ana")
luis = usuario("Luis")

print("--- Estado inicial ---")
bib.listar_materiales()

print()
print("--- Prestamos ---")
bib.prestar(ana, "L001")
bib.prestar(luis, "D001")
bib.prestar(luis, "L001")   

print()
print("--- Devoluciones ---")
bib.devolver(ana, "L001")
bib.devolver(ana, "R001")   

print()
print("--- Busqueda por titulo ---")
encontrados = bib.buscar_por_titulo("19")
for mat in encontrados:
    print(mat.descripcion())

print()
print("--- Estado final ---")
bib.listar_materiales()
print()
ana.mostrar_prestamos()
luis.mostrar_prestamos()