
"""
Demostración por consola de SymPy con comentarios exhaustivos.

Este script muestra de forma interactiva:
- Álgebra simbólica: simplify, factor, expand, subs, lambdify
- Ecuaciones y sistemas: solve, linsolve
- Cálculo: diff (derivar), integrate (integrar), limit (límites), series (series)
- Álgebra lineal: Matrix, determinante, inversa, rango, eigenvals, LUsolve
- Supuestos (assumptions) y efecto en simplificaciones: sqrt(a**2) vs Abs(b)

Estructura de ejecución:
1) Se definen funciones de demostración (una por tema).
2) Un menú de texto permite elegir la demo a ejecutar.
3) Tras cada demo, se espera Enter y se regresa al menú.
4) Opción 0 finaliza el programa.

Requisitos:
- Python 3.x
- sympy instalado:  pip install sympy
"""

# Importación de nombres específicos desde sympy en un único bloque.
# Ventajas: evita usar el prefijo 'sympy.' en cada uso y deja claro qué se usa.
from sympy import (
    # Núcleo algebraico y ecuaciones:
    symbols,     # Crea variables simbólicas (por ejemplo x, y)
    Eq,          # Representa “igualdad” simbólica, p.ej. Eq(2*x + 3, 7)
    simplify,    # Intenta reescribir una expresión a una forma más simple/canónica
    factor,      # Factoriza polinomios (p.ej. x**2 - 5*x + 6 -> (x-2)*(x-3))
    expand,      # Expande productos/potencias (p.ej. (x+y)**3)
    solve,       # Resuelve ecuaciones (expresión=0) o sistemas pequeños
    # Cálculo simbólico:
    diff,        # Derivación simbólica
    integrate,   # Integración simbólica (definida e indefinida)
    limit,       # Límites de funciones
    series,      # Serie de Taylor/Maclaurin (con término O)
    # Álgebra lineal:
    Matrix,      # Matrices simbólicas y numéricas exactas
    linsolve,    # Solución de sistemas lineales (conjunto de soluciones)
    # Funciones y constantes comunes:
    sin, cos, exp, log, pi, E, sqrt,
    lambdify,    # Convierte una expresión simbólica en función Python “rápida”
    S, Rational, # S: literales exactos (p.ej. S(1)/2), Rational(p,q): p/q exacto
    oo,          # Infinito (∞) simbólico
    Abs          # Valor absoluto simbólico
)

def pause() -> None:
    """
    Bloquea la ejecución esperando a que el usuario presione Enter.
    Se usa al final de cada demo para que alcance a leer los resultados.
    """
    input("\n[Enter] para continuar...")

def encabezado(titulo: str) -> None:
    """
    Dibuja un bloque visual con un título centrado entre líneas de '='.
    Es puramente estético para separar las secciones en consola.
    """
    print("\n" + "=" * 80)  # Línea superior de separación
    print(titulo)           # Título de la sección
    print("=" * 80)         # Línea inferior de separación

def algebra_demo() -> None:
    """
    Demostración de álgebra simbólica con cinco mini-ejemplos:
    1) simplify: reduce (x**2 - y**2)/(x - y) -> x + y, usando diferencia de cuadrados.
    2) factor: factoriza un polinomio cuadrático en binomios lineales.
    3) expand: expande (x + y)**3 según el binomio de Newton.
    4) subs: sustituye valores numéricos en una expresión simbólica.
    5) lambdify: crea una función numérica en tiempo de ejecución a partir de una expresión simbólica.
    """
    encabezado("ÁLGEBRA SIMBÓLICA")

    # Declaración de símbolos (variables simbólicas sin valor numérico).
    # 'symbols' permite declarar varias variables en una sola llamada.
    x, y = symbols('x y')

    # 1) simplify: simplificación algebraica.
    # La identidad (x^2 - y^2) = (x - y)*(x + y) permite cancelar (x - y) si no es 0.
    print("\n1) simplify: (x**2 - y**2)/(x - y)")
    expr = (x**2 - y**2) / (x - y)
    print("   Entrada :", expr)            # Muestra la expresión simbólica original
    print("   Salida  :", simplify(expr))  # Muestra el resultado simplificado: x + y

    # 2) factor: factorización de polinomios.
    print("\n2) factor: x**2 - 5*x + 6")
    fexpr = x**2 - 5*x + 6
    print("   Entrada :", fexpr)
    print("   Salida  :", factor(fexpr))   # => (x - 2)*(x - 3)

    # 3) expand: expansión polinómica.
    print("\n3) expand: (x + y)**3")
    eexpr = (x + y)**3
    print("   Entrada :", eexpr)
    print("   Salida  :", expand(eexpr))   # Expansión completa del cubo del binomio

    # 4) subs: sustitución de símbolos por valores concretos (eval exacta si aplica).
    print("\n4) subs: sustituir {x: 2, y: 3} en (x + y)**3")
    print("   Entrada :", eexpr)
    print("   Salida  :", eexpr.subs({x: 2, y: 3}))  # Evalúa (2+3)^3 = 125

    # 5) lambdify: “compila” una expresión simbólica a una función Python numérica.
    # Backend "math" usa floats escalares; para arrays, usar "numpy".
    print("\n5) lambdify: función numérica de f(x)=sin(x)+exp(x)")
    f = sin(x) + exp(x)          # Expresión simbólica
    fnum = lambdify(x, f, "math")  # Función numérica equivalente fnum(float)->float
    print("   f(0)    =", fnum(0.0))  # sin(0)+exp(0)=0+1=1.0
    print("   f(1)    =", fnum(1.0))  # sin(1)+e ≈ 0.84 + 2.718...

    pause()

def ecuaciones_demo() -> None:
    """
    Demostración de resolución de ecuaciones y sistemas lineales:
    - solve(Eq(...), variable): resuelve ecuaciones aislando la variable.
    - linsolve([ecuaciones], (variables)): resuelve sistemas lineales; devuelve un conjunto
      de tuplas (posible solución única, múltiples, paramétrica o vacío si inconsistente).
    """
    encabezado("ECUACIONES Y SISTEMAS")
    x, y = symbols('x y')

    # 1) Ecuación lineal simple 2*x + 3 = 7.
    print("\n1) solve ecuación lineal: 2*x + 3 = 7")
    sol1 = solve(Eq(2*x + 3, 7), x)  # Crea 2*x+3=7 y resuelve para x
    print("   Solución:", sol1)      # => [2]

    # 2) Ecuación cuadrática x**2 - 5*x + 6 = 0.
    print("\n2) solve cuadrática: x**2 - 5*x + 6 = 0")
    sol2 = solve(Eq(x**2 - 5*x + 6, 0), x)
    print("   Soluciones:", sol2)    # => [2, 3]

    # 3) Sistema lineal: { 2*x + y = 1 ; -x + 3*y = 9 }.
    print("\n3) sistema lineal con linsolve:")
    sistema = [Eq(2*x + y, 1), Eq(-x + 3*y, 9)]
    solset = linsolve(sistema, (x, y))  # Devuelve FiniteSet con la(s) solución(es)
    print("   Sistema:", sistema)
    print("   Solución (conjunto):", solset)  # p.ej. {(x, y)} -> {( -... , ... )}

    pause()

def calculo_demo() -> None:
    """
    Demostración de cálculo simbólico:
    - diff: calcula derivadas exactas.
    - integrate: integrales indefinidas y definidas (incluye impropias).
    - limit: límites en puntos finitos o en infinito.
    - series: series de potencias (muestra término O para el resto).
    """
    encabezado("CÁLCULO SIMBÓLICO")
    x = symbols('x')

    # 1) Derivada de un producto sin(x)*exp(x).
    print("\n1) diff: d/dx [sin(x)*exp(x)]")
    d1 = diff(sin(x)*exp(x), x)     # Aplica reglas de producto y cadena
    print("   Resultado:", d1)      # exp(x)*sin(x) + exp(x)*cos(x)

    # 2) Integral indefinida de x**2 (antiderivada).
    print("\n2) integrate indefinida: ∫ (x**2) dx")
    I1 = integrate(x**2, x)
    print("   Resultado:", I1)      # x**3/3

    # 3) Integral definida de exp(-x**2) de -∞ a ∞: integral gaussiana = sqrt(pi).
    print("\n3) integrate definida: ∫ exp(-x**2) dx de -∞ a ∞")
    I2 = integrate(exp(-x**2), (x, -oo, oo))
    print("   Resultado:", I2)      # sqrt(pi)

    # 4) Límite sin(x)/x cuando x -> 0: límite notable = 1.
    print("\n4) limit: lim_{x->0} sin(x)/x")
    L1 = limit(sin(x)/x, x, 0)
    print("   Resultado:", L1)      # 1

    # 5) Serie de Maclaurin de exp(x) hasta orden 5 (muestra el término big-O).
    print("\n5) series: expansión de exp(x) alrededor de 0 (orden 6)")
    S1 = series(exp(x), x, 0, 6)    # 1 + x + x**2/2! + ... + x**5/5! + O(x**6)
    print("   Resultado:", S1)

    pause()

def matrices_demo() -> None:
    """
    Demostración de álgebra lineal con matrices exactas (racionales si corresponde):
    - A.det(): determinante (producto de autovalores).
    - A.inv(): inversa (si det != 0); exacta cuando A es de enteros/racionales.
    - A.rank(): rango (número de filas/columnas linealmente independientes).
    - A.eigenvals(): diccionario { autovalor: multiplicidad }.
    - A.LUsolve(b): resuelve A*x = b mediante factorización LU (eficiente).
    """
    encabezado("ÁLGEBRA LINEAL CON MATRICES")

    # Matriz 2x2 y vector columna b para el sistema A*x=b.
    # Nótese que SymPy usa objetos exactos: 1, 2, 3, 4 son enteros exactos.
    A = Matrix([[1, 2], [3, 4]])
    b = Matrix([5, 6])

    print("\nMatriz A:")
    print(A)  # Imprime en formato matricial legible
    print("\nVector b:")
    print(b)

    # 1) Determinante de A: si es 0, A no es invertible.
    print("\n1) det(A):")
    print("   ", A.det())  # Para [[1,2],[3,4]] el determinante es -2

    # 2) Inversa de A: existe si det(A) != 0.
    print("\n2) inv(A):")
    print("   ", A.inv())  # Inversa exacta con fracciones

    # 3) Rango de A: máximo número de filas independientes.
    print("\n3) rank(A):")
    print("   ", A.rank())

    # 4) Valores propios y multiplicidades (espectro de A).
    print("\n4) eigenvals(A): valores propios (con multiplicidades)")
    print("   ", A.eigenvals())

    # 5) Resolver A*x = b usando LU: más rápido que inv(A)*b y estable.
    print("\n5) Resolver A*x = b con LUsolve:")
    x_sol = A.LUsolve(b)
    print("   Solución x:", x_sol)  # Vector solución exacta

    pause()

def supuestos_demo() -> None:
    """
    Demostración de 'assumptions' (supuestos) en símbolos:
    - Declarar a como positivo (a>0) permite simplificar sqrt(a**2) -> a.
    - Sin supuestos, sqrt(b**2) debe ser seguro para todo b, por eso devuelve Abs(b).
    """
    encabezado("SUPUESTOS (ASSUMPTIONS) Y ABS")

    # 'positive=True' añade el predicado (supuesto) a>0 al símbolo 'a'.
    a = symbols('a', positive=True)
    # 'b' no tiene supuestos (puede ser negativo, cero o positivo).
    b = symbols('b')

    print("\n1) sqrt(a**2) con a>0 se simplifica a a")
    print("   Entrada :", sqrt(a**2))             # Muestra la forma original
    print("   Salida  :", simplify(sqrt(a**2)))   # Con a>0, sqrt(a**2) = a

    print("\n2) sqrt(b**2) sin supuestos se expresa como Abs(b)")
    print("   Entrada :", sqrt(b**2))
    print("   Salida  :", simplify(sqrt(b**2)))   # Seguro para todo b: |b|

    pause()

def menu() -> None:
    """
    Imprime el menú principal con las opciones disponibles.
    Se llama antes de leer la opción del usuario en cada iteración del bucle.
    """
    print("\n" + "=" * 80)
    print("DEMO DE SYMPY POR CONSOLA")
    print("=" * 80)
    print("1) Álgebra simbólica (simplify, factor, expand, subs, lambdify)")
    print("2) Ecuaciones y sistemas (solve, linsolve)")
    print("3) Cálculo (diff, integrate, limit, series)")
    print("4) Álgebra lineal (Matrix, det, inv, rank, eigenvals, LUsolve)")
    print("5) Supuestos (assumptions) y Abs")
    print("0) Salir")

def main() -> None:
    """
    Bucle interactivo:
    - 'acciones' es un diccionario que mapea strings del menú a funciones.
    - Se muestra el menú, se lee la entrada del usuario y se ejecuta la demo elegida.
    - '0' rompe el bucle y finaliza el programa.
    - Cualquier entrada no válida muestra un mensaje y vuelve a pedir opción.
    """
    acciones = {
        "1": algebra_demo,    # Opción 1 -> ejecutar algebra_demo()
        "2": ecuaciones_demo, # Opción 2 -> ejecutar ecuaciones_demo()
        "3": calculo_demo,    # Opción 3 -> ejecutar calculo_demo()
        "4": matrices_demo,   # Opción 4 -> ejecutar matrices_demo()
        "5": supuestos_demo,  # Opción 5 -> ejecutar supuestos_demo()
    }

    while True:  # Repite hasta que el usuario elija “0”
        menu()
        op = input("Seleccione una opción: ").strip()  # .strip() limpia espacios
        if op == "0":
            print("Hasta luego.")   # Mensaje de despedida
            break                   # Sale del bucle y termina main()

        # Recupera la función asociada a la opción; si no existe, es inválida.
        accion = acciones.get(op)
        if accion is None:
            print("Opción no válida. Intente nuevamente.")
        else:
            # Llama a la función demo correspondiente (sin argumentos).
            accion()

# Punto de entrada del script: solo se ejecuta main() si el archivo se corre directamente.
# Si este archivo se importa desde otro módulo, no se ejecuta el menú.
if __name__ == "__main__":
    main()
