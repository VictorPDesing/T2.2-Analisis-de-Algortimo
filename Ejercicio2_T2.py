def sumar_rango_recursivo(lista, pi, pf):
    if pi > pf:
        return 0
    
    return lista[pi] + sumar_rango_recursivo(lista, pi + 1, pf)


def main():
    n = int(input("¿Cuántos números tendra la lista?: "))
    while n <= 0:
        print("El tamaño debe ser mayor a 0.")
        n = int(input("¿Cuántos numeros va a tener la lista?: "))

    mi_lista = []
    print("\n--- LLENADO DE LA LISTA ---")
    for i in range(n):
        num = int(input(f"Ingrese el numero para la posición {i + 1}: "))
        mi_lista.append(num)

    print(f"\nLista creada: {mi_lista}")
    print("-" * 30)
    
    pi = int(input("Ingrese posición inicial a sumar (PI): "))
    pf = int(input("Ingrese posición final a sumar (PF): "))
    

    idx_inicial = pi - 1
    idx_final = pf - 1
    
    if idx_inicial < 0 or idx_final >= len(mi_lista) or idx_inicial > idx_final:
        print("Error: Posiciones fuera de rango o invalidas.")
        return

    resultado = sumar_rango_recursivo(mi_lista, idx_inicial, idx_final)
    
    print(f"\nResultado de la suma recursiva: {resultado}")

if __name__ == "__main__":
    main()