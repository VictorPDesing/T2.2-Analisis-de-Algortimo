def sumar_rango_recursivo(lista, pi, pf):
    if pi > pf:
        return 0
    
    return lista[pi] + sumar_rango_recursivo(lista, pi + 1, pf)


def main():
    mi_lista = [2, 4, 6, 3]
    print(f"Lista de prueba: {mi_lista}")
    
    pi = int(input("Ingrese posición inicial (PI): "))
    pf = int(input("Ingrese posición final (PF): "))
    
    idx_inicial = pi - 1
    idx_final = pf - 1
    
    if idx_inicial < 0 or idx_final >= len(mi_lista) or idx_inicial > idx_final:
        print("Error: Posiciones fuera de rango o inválidas.")
        return

    resultado = sumar_rango_recursivo(mi_lista, idx_inicial, idx_final)
    
    print(f"Resultado de la suma recursiva: {resultado}")

if __name__ == "__main__":
    main()