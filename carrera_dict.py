inscritos_actuales = 99

info_categorias = {
    "1": ("Preescolar", 50, "2 vueltas"),
    "2": ("Primaria 1-3", 50, "3 vueltas"),
    "3": ("Primaria 4-6", 50, "4 vueltas"),
    "4": ("Secundaria", 80, "7 km"),
    "5": ("Preparatoria", 80, "7 km"),
    "6": ("Universitarios", 80, "7 km"),
    "7": ("Empleados 22-39", 80, "7 km"),
    "8": ("Empleados 40-49", 80, "7 km"),
    "9": ("Empleados 50+", 80, "7 km")
}

print("--- registro carrera de las estrellas (DICT) ---")

try:
    n1 = input("nombre corredor 1: ")
    if not n1:
        print("error: nombre vacio")
        raise Exception
    
    e1 = int(input("edad 1: "))
    c1 = input("elije categoria (1-9): ")
    
    cat_data1 = info_categorias.get(c1)
    if not cat_data1:
        print("error: categoria no valida")
        raise Exception
    
    p1 = cat_data1[1]

    tipo = input("Individual (I) o Pareja (P): ").upper()

    if tipo == "P":
        n2 = input("nombre corredor 2: ")
        if not n2:
            print("error: nombre 2 vacio")
            raise Exception
            
        c2 = input("categoria corredor 2: ")
        cat_data2 = info_categorias.get(c2)
        
        if not cat_data2:
            print("error: categoria 2 no valida")
            raise Exception
        
        p2 = cat_data2[1]

        if p1 == p2:
            total = 80 if p1 == 50 else 150
            print(f"total promo pareja: {total}")
            
            inscritos_actuales += 1
            res1 = "Ganada" if inscritos_actuales <= 100 else "Agotada"
            print(f"{n1}: Medalla {res1} (#{inscritos_actuales})")
            
            inscritos_actuales += 1
            res2 = "Ganada" if inscritos_actuales <= 100 else "Agotada"
            print(f"{n2}: Medalla {res2} (#{inscritos_actuales})")
        else:
            print("error: las categorias tienen precios distintos")
            raise Exception
    else:
        print(f"total a pagar: {p1}")
        inscritos_actuales += 1
        res = "Ganada" if inscritos_actuales <= 100 else "Agotada"
        print(f"Medalla {res} (#{inscritos_actuales})")

except ValueError:
    print("error: la edad debe ser un numero entero")
except Exception:
    pass