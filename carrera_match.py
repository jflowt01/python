inscritos_actuales = 99

print("--- registro carrera de las estrellas (MATCH) ---")

try:
    nombre1 = input("nombre corredor 1: ")
    if nombre1 == "":
        print("error: nombre vacio")
        raise Exception

    edad1 = int(input("edad corredor 1: "))
    
    cat1 = input("elige categoria (1-9): ")
    match cat1:
        case "1" | "2" | "3":
            precio1 = 50
        case "4" | "5" | "6" | "7" | "8" | "9":
            precio1 = 80
        case _:
            print("error: categoria no valida")
            raise Exception

    tipo = input("Inscripcion Individual (I) o Pareja (P): ").upper()

    match tipo:
        case "P":
            nombre2 = input("nombre corredor 2: ")
            if nombre2 == "":
                print("error: nombre 2 vacio")
                raise Exception
            
            edad2 = int(input("edad corredor 2: "))
            cat2 = input("categoria corredor 2 (1-9): ")
            
            match cat2:
                case "1" | "2" | "3":
                    precio2 = 50
                case "4" | "5" | "6" | "7" | "8" | "9":
                    precio2 = 80
                case _:
                    print("error: categoria 2 no valida")
                    raise Exception

            if precio1 == precio2:
                total = 80 if precio1 == 50 else 150
                print(f"total a pagar pareja: {total}")
                
                inscritos_actuales += 1
                s1 = "Ganada" if inscritos_actuales <= 100 else "Agotada"
                print(f"{nombre1}: medalla {s1} (#{inscritos_actuales})")
                
                inscritos_actuales += 1
                s2 = "Ganada" if inscritos_actuales <= 100 else "Agotada"
                print(f"{nombre2}: medalla {s2} (#{inscritos_actuales})")
            else:
                print("error: las categorias tienen precios distintos")
                raise Exception
        case "I":
            print(f"total a pagar: {precio1}")
            inscritos_actuales += 1
            s = "Ganada" if inscritos_actuales <= 100 else "Agotada"
            print(f"medalla {s} (#{inscritos_actuales})")
        case _:
            print("error: tipo de registro no valido")
            raise Exception

except ValueError:
    print("error: la edad debe ser un numero entero")
except Exception:
    pass