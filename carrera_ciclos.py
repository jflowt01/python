inscritos_actuales = 99

# Usamos un ciclo while para mantener el programa abierto hasta que se decida salir
ejecutando = True

while ejecutando:
    print("\n--- registro carrera de las estrellas (VERSION CICLOS) ---")
    
    try:
        tipo = input("inscripcion individual (I) o pareja (P)? (o 'salir' para terminar): ").upper()
        
        if tipo == "SALIR":
            ejecutando = False
            continue
            
        # Determinamos cuantos registros procesar segun el tipo
        cantidad_corredores = 0
        if tipo == "I":
            cantidad_corredores = 1
        elif tipo == "P":
            cantidad_corredores = 2
        else:
            print("error: tipo de inscripcion no valido")
            continue

        nombres = []
        precios = []

        # Ciclo for para capturar los datos de los corredores de forma dinamica
        for i in range(cantidad_corredores):
            num = i + 1
            nom = input(f"nombre corredor {num}: ")
            if nom == "":
                print(f"error: el nombre {num} no puede estar vacio")
                raise Exception
            
            edad = int(input(f"edad corredor {num}: "))
            
            print("1-preescolar, 2-pri 1-3, 3-pri 4-6, 4-secu, 5-prepa, 6-uni, 7-emp 22-39, 8-emp 40-49, 9-emp 50+")
            cat = input(f"elige categoria corredor {num} (1-9): ")
            
            # Validacion de categoria con operador in
            if cat in ["1", "2", "3"]:
                precios.append(50)
            elif cat in ["4", "5", "6", "7", "8", "9"]:
                precios.append(80)
            else:
                print(f"error: categoria {cat} no valida")
                raise Exception
            
            nombres.append(nom)

        # Logica de cobro
        if tipo == "P":
            if precios[0] != precios[1]:
                print("error: las categorias tienen precios distintos. haga registros individuales.")
                raise Exception
            
            total = 80 if precios[0] == 50 else 150
            print(f"total promo pareja: {total}")
        else:
            print(f"total a pagar: {precios[0]}")

        # Ciclo for para la entrega secuencial de medallas
        for n in nombres:
            inscritos_actuales += 1
            if inscritos_actuales <= 100:
                print(f"{n}: medalla ganada! (#{inscritos_actuales})")
            else:
                print(f"{n}: medalla agotada (#{inscritos_actuales})")

    except ValueError:
        print("error: la edad debe ser un numero entero")
    except Exception:
        # El programa vuelve al inicio del ciclo while tras un error
        pass

print("programa finalizado.")