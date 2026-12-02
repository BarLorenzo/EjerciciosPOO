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

        