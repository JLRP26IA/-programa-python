"""
Autor: Jimy Leandro Rodriguez Pineda
Grupo: 213022_696
Programa: Ingeniería en Inteligencia Artificial y Ciencia de Datos
"""

import os
import sys


def inicializar_inventario() -> list[list]:
    return [
        ["OF-001", "Resma papel carta", 30, 20],
        ["OF-002", "Bolígrafos negros (caja x12)", 40, 15],
        ["OF-003", "Tóner impresora láser", 12, 6],
        ["OF-004", "Grapadoras metálicas", 20, 10],
        ["OF-005", "Carpetas colgantes (paquete)", 25, 12],
    ]


def solicitar_entero_no_negativo(mensaje: str) -> int:
    while True:
        try:
            valor = int(input(mensaje).strip())
            if valor >= 0:
                return valor
            print("   [Error] Ingrese un entero mayor o igual a 0.")
        except ValueError:
            print("   [Error] Entrada inválida.")


def solicitar_texto_no_vacio(mensaje: str) -> str:
    while True:
        texto = input(mensaje).strip()
        if texto:
            return texto
        print("   [Error] El campo no puede estar vacío.")


def buscar_indice_por_codigo(inventario: list[list], codigo: str) -> int:
    buscado = codigo.strip().upper()
    for idx, fila in enumerate(inventario):
        if str(fila[0]).strip().upper() == buscado:
            return idx
    return -1


def calcular_cantidad_a_pedir(stock_actual: int, stock_minimo: int, stock_ideal: int) -> int:
    if stock_actual < stock_minimo:
        return max(0, stock_ideal - stock_actual)
    return 0


def mostrar_matriz_parametros(inventario: list[list]) -> None:
    print("\n" + "=" * 84)
    print(f"{'Código':<10} | {'Artículo':<34} | {'Stock Ideal':>12} | {'Stock Mín.':>12}")
    print("=" * 84)
    for codigo, nombre, stock_ideal, stock_minimo in inventario:
        print(f"{codigo:<10} | {nombre:<34} | {stock_ideal:>12} | {stock_minimo:>12}")
    print("=" * 84)


def registrar_evaluacion(fila: list, stock_actual: int, registro_actual: dict[str, dict]) -> dict:
    codigo, nombre, stock_ideal, stock_minimo = fila
    cantidad_pedir = calcular_cantidad_a_pedir(stock_actual, stock_minimo, stock_ideal)
    datos = {
        "codigo": codigo,
        "nombre": nombre,
        "stock_ideal": stock_ideal,
        "stock_minimo": stock_minimo,
        "stock_actual": stock_actual,
        "requiere": cantidad_pedir > 0,
        "cantidad_pedir": cantidad_pedir,
    }
    registro_actual[codigo] = datos
    return datos


def consultar_todos_los_articulos(inventario: list[list], registro_actual: dict[str, dict]) -> None:
    for idx, fila in enumerate(inventario, start=1):
        codigo, nombre, stock_ideal, stock_minimo = fila
        print(f"\n[{idx}/{len(inventario)}] {codigo} - {nombre} (Ideal: {stock_ideal} | Mínimo: {stock_minimo})")
        stock_actual = solicitar_entero_no_negativo(f"   Stock actual de '{nombre}': ")
        registrar_evaluacion(fila, stock_actual, registro_actual)


def consultar_articulo_especifico(inventario: list[list], registro_actual: dict[str, dict]) -> None:
    mostrar_matriz_parametros(inventario)
    while True:
        codigo = solicitar_texto_no_vacio("\nCódigo del artículo: ").upper()
        indice = buscar_indice_por_codigo(inventario, codigo)
        if indice != -1:
            break
        print(f"   [Error] El código '{codigo}' no existe. Ingrese un código existente.")

    fila = inventario[indice]
    _, nombre, stock_ideal, stock_minimo = fila
    print(f"\n{nombre} ({fila[0]}) | Ideal: {stock_ideal} | Mínimo: {stock_minimo}")
    stock_actual = solicitar_entero_no_negativo(f"Stock actual de '{nombre}': ")
    datos = registrar_evaluacion(fila, stock_actual, registro_actual)
    estado = "SÍ" if datos["requiere"] else "NO"
    print(f"-> Requiere abastecimiento: {estado} | Cantidad a pedir: {datos['cantidad_pedir']}")


def gestionar_consulta_stock(inventario: list[list], registro_actual: dict[str, dict]) -> bool:
    while True:
        print("\na) Revisar stock actual de TODOS los artículos")
        print("b) Ingresar stock actual de 1 ARTÍCULO ESPECÍFICO")
        eleccion = input("Seleccione (a/b): ").strip().lower()
        if eleccion == "a":
            consultar_todos_los_articulos(inventario, registro_actual)
            break
        if eleccion == "b":
            consultar_articulo_especifico(inventario, registro_actual)
            break
        print("   [Error] Seleccione 'a' o 'b'.")

    mostrar_resumen_abastecimiento(inventario, registro_actual)
    return esperar_enter_o_esc()


def mostrar_resumen_abastecimiento(inventario: list[list], registro_actual: dict[str, dict]) -> None:
    print("\n" + "=" * 116)
    print("RESUMEN DE REABASTECIMIENTO")
    print("=" * 116)
    print(
        f"{'Artículo':<30} | {'Stock Ideal':>11} | {'Stock Mín.':>10} | "
        f"{'Stock Act.':>10} | {'Requiere':<8} | {'Cuánto pedir':>12}"
    )
    print("-" * 116)

    total_a_abastecer = 0
    total_unidades = 0

    for codigo, nombre, stock_ideal, stock_minimo in inventario:
        if codigo in registro_actual:
            datos = registro_actual[codigo]
            stock_act_str = str(datos["stock_actual"])
            requiere = datos["requiere"]
            cant = datos["cantidad_pedir"]
        else:
            stock_act_str = "Sin dato"
            requiere = False
            cant = 0

        requiere_str = "SÍ" if requiere else "NO"
        print(
            f"{nombre:<30} | {stock_ideal:>11} | {stock_minimo:>10} | "
            f"{stock_act_str:>10} | {requiere_str:<8} | {cant:>12}"
        )
        if requiere:
            total_a_abastecer += 1
            total_unidades += cant

    print("-" * 116)
    print(f"Artículos que requieren abastecimiento: {total_a_abastecer} de {len(inventario)}")
    print(f"Total de unidades a pedir           : {total_unidades}")
    print("=" * 116)


def esperar_enter_o_esc() -> bool:
    print("\nOprima [ENTER] para volver al menú principal o [ESC] para cerrar programa...")
    if os.name == "nt":
        import msvcrt

        while True:
            tecla = msvcrt.getch()
            if tecla == b"\x1b":
                return True
            if tecla == b"\r":
                return False
            if tecla in (b"\x00", b"\xe0"):
                msvcrt.getch()
    else:
        import termios
        import tty

        fd = sys.stdin.fileno()
        config_original = termios.tcgetattr(fd)
        try:
            tty.setraw(fd)
            while True:
                caracter = sys.stdin.read(1)
                if caracter == "\x1b":
                    return True
                if caracter in ("\r", "\n"):
                    return False
        finally:
            termios.tcsetattr(fd, termios.TCSADRAIN, config_original)


def main() -> None:
    matriz_inventario = inicializar_inventario()
    registro_actual: dict[str, dict] = {}

    while True:
        print("\n--- MENÚ PRINCIPAL ---")
        print("1. Ingresar/revisar stock actual y generar resumen")
        print("2. Ver matriz de parámetros")
        print("3. Ver resumen actual")
        opcion = input("Seleccione una opción (1-3): ").strip()

        if opcion == "1":
            if gestionar_consulta_stock(matriz_inventario, registro_actual):
                break
        elif opcion == "2":
            mostrar_matriz_parametros(matriz_inventario)
        elif opcion == "3":
            mostrar_resumen_abastecimiento(matriz_inventario, registro_actual)
            if esperar_enter_o_esc():
                break
        else:
            print("   [Error] Opción no válida.")

    print("\nPrograma finalizado.")


if __name__ == "__main__":
    main()