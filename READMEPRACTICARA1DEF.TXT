Gestor de sesiones de aula RA1, criterios d, e y f

1. Explicación del modelo
El programa modela las sesiones de uso de un aula en un centro de formación, todo gira en torno a la clase SesionAula, definida en sesion_aula.py.

2. Diferencia entre clase e instancia
La clase en nuestro caso sesionaula es el molde, define qué datos y que métodos tendrán las instancias que se creen a partir de ella, en cambio, una instancia (por ejemplo sesion1) es un objeto creado a partir de la clase, con sus propios datos y su propia identidad.


3. __init__, __new__ y __del__
-__new__ crea el objeto.
-__init__ inicializa el objeto ya creado. Aquí se validan los datos, se normalizan y se crean los atributos
-__del__ es el destructor, se llama cuando el objeto va a ser destruido. 

4. Justificación del uso de with

with garantiza que __exit__`se ejecute siempre al salir del bloque, haya o no excepción. Así el fichero de registro se cierra "de forma determinista" (es decir que se cierra de verdad y todos los recursos asociados no como con __del__),
    de esta forma No hay que acordarse de llamar a close() y si ocurre un error dentro del bloque, el fichero se cierra igualmente

5. Ejemplos de ejecución
Ejecución del programa:

    1. Crear dos cuentas
    Cuenta 1: Nombre: Ana | Dominio: formacion.local
    Cuenta 2: Nombre: Luis | Dominio: formacion.local

    2. Mostrar __dict__
    cuenta1.__dict__: {'nombre': 'Ana', '_email': 'ana@formacion.local', '_CuentaUsuario__password_hash': 'hash_1234', '_activa': True, '_intentos_fallidos': 0}
    cuenta2.__dict__: {'nombre': 'Luis', '_email': 'luis@formacion.local', '_CuentaUsuario__password_hash': 'hash_abcd', '_activa': True, '_intentos_fallidos': 0}

    === 3. Son objetos distintos ===
    cuenta1 is cuenta2: False
    id(cuenta1): 1487227635424
    id(cuenta2): 1487227488848
    id(cuenta1) == id(cuenta2): False
    type(cuenta1): <class '__main__.CuentaUsuario'>

    4. Enviar mensajes a los métodos
    ¿cuenta1 activa? True
    ¿cuenta1 puede iniciar sesión? True
    Email de cuenta1: ana@formacion.local
    Email nuevo de cuenta1: ana.nueva@formacion.local
    Error controlado: El email debe terminar en formacion.local

    5. Modificar una cuenta no afecta a la otra
    Intento fallido 1 - ¿cuenta1 activa? True
    Intento fallido 2 - ¿cuenta1 activa? True
    Intento fallido 3 - ¿cuenta1 activa? False
    cuenta1 puede iniciar sesión: False
    cuenta2 puede iniciar sesión: True
    cuenta2 sigue activa: True
    Tras reiniciar y activar, cuenta1 puede iniciar sesión: True

    6. Atributo de clase
    CuentaUsuario.MAX_INTENTOS: 3
    cuenta1.MAX_INTENTOS: 3
    cuenta2.MAX_INTENTOS: 3
    'MAX_INTENTOS' en cuenta1.__dict__: False
    7. Atributo privado y name mangling
    En __dict__ aparece como _CuentaUsuario__password_hash
    Acceso con name mangling: hash_1234
    Es una protección por convención para evitar accesos por accidente.
    PS C:\Users\barbe\Documents\GitHub\EjerciciosPOO> 

6. Limitaciones de __del__

No es determinista es decir no se sabe exactamente cuándo se ejecuta además, puede no ejecutarse al finalizar el programa, o ejecutarse en un momento en el que algunos objetos ya no existen, las excepciones dentro de __del__ se ignoran, por lo que hay que protegerlo con try/except.
Por todo ello no debe usarse para cerrar ficheros, solo para avisos o limpieza básica. La liberación de recursos se hace con with