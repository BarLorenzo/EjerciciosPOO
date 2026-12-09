 Sistema de gestión de una biblioteca universitaria

1. ¿Qué es?

Programa en Python que gestiona los fondos y los préstamos de la biblioteca de un centro de FP
Modela materiales (donde se incluye las subclases a continuacion mencionadas) libros, revistas, libros digitales, usuarios y la propia biblioteca

El programa principal está al final del fichero, crea 3 materiales, 2 usuarios,
hace varios préstamos y devoluciones y muestra el estado final.


2. Casos de uso

Añadir un material a la biblioteca 
Listar los materiales 
Prestar un material 
Prestar un material ya prestado 
Prestar un código que no existe 
Devolver un material 
Devolver un material que el usuario no tiene 
Buscar por título 
Ver los préstamos de un usuario 

3.Validaciones

Los constructores lanzan ValueError si los datos no son válidos como es el caso de
codigo, titulo, autor, periodicidad, formato o nombre si están vacíos,
tambien si el año es menor o igual a 0, ISBN con menso de 13 caracteres, numero de revista menor que 1...

4. Salida esperada

Al ejecutar el programa obtenemos: 

--- Estado inicial ---
Materiales de la biblioteca Biblioteca FP Venancio Blanco :
Codigo: L001; Título: Cien años de soledad; Año: 1967; Autor: Gabriel García Márquez; ISBN: 9788437604947 ; Estado: disponible
Codigo: R001; Título: National Geographic; Año: 2023; Numero: 12; Periodicidad: Mensual ; Estado: disponible
Codigo: D001; Título: 1984; Año: 1949; Autor: George Orwell; ISBN: 9780451524935; Formato: PDF; Tamaño: 2.5 ; Estado: disponible

--- Prestamos ---
Material Cien años de soledad prestado a Ana
Material 1984 prestado a Luis
El material Cien años de soledad no esta disponible

--- Devoluciones ---
Material Cien años de soledad devuelto por Ana
Ana no tiene prestado el material National Geographic

--- Busqueda por titulo ---
Codigo: D001; Título: 1984; Año: 1949; Autor: George Orwell; ISBN: 9780451524935; Formato: PDF; Tamaño: 2.5

--- Estado final ---
Materiales de la biblioteca Biblioteca FP Venancio Blanco :
Codigo: L001; Título: Cien años de soledad; Año: 1967; Autor: Gabriel García Márquez; ISBN: 9788437604947 ; Estado: disponible
Codigo: R001; Título: National Geographic; Año: 2023; Numero: 12; Periodicidad: Mensual ; Estado: disponible
Codigo: D001; Título: 1984; Año: 1949; Autor: George Orwell; ISBN: 9780451524935; Formato: PDF; Tamaño: 2.5 ; Estado: prestado

El usuario Ana no tiene materiales prestados
Prestamos de Luis :
  - Codigo: D001; Título: 1984; Año: 1949; Autor: George Orwell; ISBN: 9780451524935; Formato: PDF; Tamaño: 2.5
PS C:\Users\barbe\Documents\GitHub\EjerciciosPOO> 