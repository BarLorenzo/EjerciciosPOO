"""Práctica integradora RA1  d, e y f: Gestor de sesiones de aula.

Contiene la clase SesionAula, que se crea validando sus datos, abre un
registro en un fichero y lo cierra de forma segura con la sentencia with.
"""


class SesionAula: 
    
    '''Clase principal de la práctica'''

    # Atributos de clase (compartidos por todas las instancias)
    centro = "CFGS Python"
    total_sesiones = 0

    def __init__(self, aula, profesor, alumnos, log_path):
        """Crea e inicializa una sesión (instancia) validando los datos."""
        # Validación de aula
        if not isinstance(aula, str) or aula.strip() == "":
            raise ValueError("El aula no puede estar vacía")

        # Validación de profesor
        if not isinstance(profesor, str) or profesor.strip() == "":
            raise ValueError("El profesor no puede estar vacío")

        # Validación de alumnos
        if not isinstance(alumnos, int) or isinstance(alumnos, bool):
            raise ValueError("El número de alumnos debe ser un entero")
        if alumnos <= 0:
            raise ValueError("El número de alumnos debe ser positivo")

        # Validación de la ruta del log
        if not isinstance(log_path, str) or log_path.strip() == "":
            raise ValueError("La ruta del log no puede estar vacía")

        
        self.aula = aula.strip()
        self.profesor = profesor.strip()
        self.alumnos = alumnos
        self.log_path = log_path.strip()

       
        self._log = None
        self._cerrada = False

        
        SesionAula.total_sesiones = SesionAula.total_sesiones + 1

    def __enter__(self):
        """Abre el log y escribe la línea de inicio"""
        self._log = open(self.log_path, "a", encoding="utf-8")
        self._cerrada = False
        self._log.write("Inicio de sesión: aula " + self.aula
                        + ", profesor " + self.profesor
                        + ", alumnos " + str(self.alumnos) + "\n")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        """Escribe la línea de fin y cierra el fichero."""

        if self._log is not None and not self._log.closed:
            if exc_type is None:
                self._log.write("Fin de sesión\n")
            else:
                self._log.write("Error en la sesión: " + exc_type.__name__ + "\n")
            self._log.close()

        self._cerrada = True
        return False

    def registrar(self, mensaje):
        """Escribe un mensaje en el registro """

        if self._log is None or self._log.closed:
            raise RuntimeError("El registro no está abierto")
        self._log.write(mensaje + "\n")

    def __del__(self):
        """Muestra un aviso si la sesión no se cerró con with"""
        try:
            if getattr(self, "_cerrada", True) is False:
                print("__del__: aviso, la sesión de", self.aula,
                      "no se cerró con with")
        except Exception:
            pass


def main():
    """Ejemplos de istancias de la clase y coimprobacion de su funcionamiento """

    print("=== 1. Creación de instancias ===")
    sesion1 = SesionAula("Aula 1", "Juan", 20, "sesion1.log")
    sesion2 = SesionAula("  Aula 2  ", "Marta", 15, "sesion2.log")

    print("\n=== 2. __dict__, type() e isinstance() ===")
    print("sesion1.__dict__:", sesion1.__dict__)
    print("sesion2.__dict__:", sesion2.__dict__)
    print("type(SesionAula):", type(SesionAula))
    print("type(sesion1):", type(sesion1))
    print("isinstance(sesion1, SesionAula):", isinstance(sesion1, SesionAula))
    print("sesion1 is sesion2:", sesion1 is sesion2)

    print("\n=== 3. Atributo de clase frente a atributo de instancia ===")
    print("SesionAula.centro:", SesionAula.centro)
    print("sesion1.centro:", sesion1.centro)
    print("sesion2.centro:", sesion2.centro)
    sesion1.centro = "Otro centro"
    print("Tras asignar sesion1.centro = Otro centro:")
    print("SesionAula.centro:", SesionAula.centro)
    print("sesion1.centro:", sesion1.centro)
    print("sesion2.centro:", sesion2.centro)
    print("sesion1.__dict__:", sesion1.__dict__)

    print("\n=== 4. Uso correcto de with ===")
    with sesion1 as s:
        s.registrar("Se explica el tema 1")
        s.registrar("Se hacen ejercicios")
    print("sesion1._cerrada:", sesion1._cerrada)

    with sesion2 as s:
        s.registrar("Examen de la unidad 2")
    print("sesion2._cerrada:", sesion2._cerrada)

    print("\n=== 5. Excepción dentro de un with ===")
    sesion3 = SesionAula("Aula 3", "Luis", 10, "sesion3.log")
    try:
        with sesion3 as s:
            s.registrar("Antes del error")
            raise ValueError("Fallo simulado")
    except ValueError as error:
        print("Excepción capturada fuera del with:", error)
    print("sesion3._cerrada:", sesion3._cerrada)

    print("\n=== 6. Registrar fuera de un with ===")
    try:
        sesion3.registrar("Esto falla")
    except RuntimeError as error:
        print("Error controlado:", error)

    print("\n=== 7. Validación del constructor ===")
    try:
        SesionAula("", "Ana", 5, "x.log")
    except ValueError as error:
        print("Error controlado:", error)
    try:
        SesionAula("Aula 4", "Ana", -3, "x.log")
    except ValueError as error:
        print("Error controlado:", error)

    print("\n=== 8. __del__ como aviso (sesión sin with) ===")
    sesion4 = SesionAula("Aula 4", "Ana", 8, "sesion4.log")
    del sesion4

    print("\n=== 9. Total de sesiones ===")
    print("SesionAula.total_sesiones:", SesionAula.total_sesiones)


if __name__ == "__main__":
    main()