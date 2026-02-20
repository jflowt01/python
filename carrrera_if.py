inscritos_actuales = 99

print("--- registro carrera de las estrellas (IF) ---")

try:
    nombre1 = input("nombre corredor 1: ")
    if nombre1 == "":
        print("error: el nombre no puede estar vacio")
        raise Exception
        
    edad1 = int(input("edad corredor 1: "))
    genero1 = input("genero (M/F): ").upper()
    if genero1 != "M" and genero1 != "F":
        print("error: genero no valido")
        raise Exception

    print("1-preescolar, 2-pri 1-3, 3-pri 4-6, 4-secu, 5-prepa, 6-uni, 7-emp 22-39, 8-emp 40-49, 9-emp 50+")
    cat1 = input("elige categoria (1-9): ")

    if cat1 == "1" or cat1 == "2" or cat1 == "3":
        precio1 = 50
    elif cat1 == "4" or cat1 == "5" or cat1 == "6" or cat1 == "7" or cat1 == "8" or cat1 == "9":
        precio1 = 80
    else:
        print("error: categoria no valida")
        raise Exception

    tipo = input("inscripcion individual (I) o pareja (P)?: ").upper()

    if tipo == "P":
        nombre2 = input("nombre corredor 2: ")
        if nombre2 == "":
            print("el nombre 2 no puede estar vacio")
            raise Exception
        edad2 = int(input("edad corredor 2: "))
        cat2 = input("categoria corredor 2 (1-9): ")

        if cat2 == "1" or cat2 == "2" or cat2 == "3":
            precio2 = 50
        elif cat2 == "4" or cat2 == "5" or cat2 == "6" or cat2 == "7" or cat2 == "8" or cat2 == "9":
            precio2 = 80
        else:
            print("categoria 2 no valida")
            raise Exception

        if precio1 != precio2:
            print("error: las categorias tienen precios distintos. haga la inscripcion por cada participante.")
            raise Exception
        else:
            if precio1 == 50:
                total = 80
            else:
                total = 150
            
            print(f"total a pagar por pareja: {total}")
            
            inscritos_actuales += 1
            status1 = "Ganada" if inscritos_actuales <= 100 else "Agotada"
            print(f"{nombre1}: medalla {status1}! (#{inscritos_actuales})")
                
            inscritos_actuales += 1
            status2 = "Ganada" if inscritos_actuales <= 100 else "Agotada"
            print(f"{nombre2}: medalla {status2}! (#{inscritos_actuales})")
    else:
        print(f"total a pagar: {precio1}")
        inscritos_actuales += 1
        status = "Ganada" if inscritos_actuales <= 100 else "Agotada"
        print(f"medalla {status}! (#{inscritos_actuales})")

except ValueError:
    print("error: la edad debe ser un numero entero")
except Exception:
    pass