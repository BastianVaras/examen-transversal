
recorridos ={
    "R001": ["Santiago", "Valparaiso", 120, "normal", "dia", True],
    "R002": ["Santiago", "Concepcion", 500, "cama", "noche", True ],
    "R003": ["La Serena", "Coquimbo", 15, "normal", "dia", False],
    "R004": ["Temuco", "Valdivia", 165, "semi-cama,", "dia", True],
    "R005": ["Iquique", "Arica", 310, "cama", "noche", False],
    "R006": ["Santiago","Rancagua", 90, "normal", True]
    }

venta = {
    "R001": [7990, 20],
    "R002": [25990, 0],
    "R003": [1990, 35],
    "R004": [12990, 8],
    "R005": [18990, 3],
    "R006": [4990, 12]
    
        
}
def menu():
    print("=====MENU PRINCIPAL");
    print("1. Asientos por ciudad de origen");
    print("2. Busqueda de recorridos por rango de precio");
    print("3. Actualizar precio de recorrido");
    print("4. Agregar recorrido");
    print("5. Eliminar recorrido");
    print("6. Salir")

def leeropc():
    opc = int(input("Ingrese una opcion: "));
    try:
        if opc >= 1 and opc <=6:
            return opc;
        else: 
          raise ValueError;
    except ValueError:
        print("Ingrese una opcion valida de 1 a 6");

def asientos_origen(origen, asientos):
 for origen in recorridos["Santiago", "La Serena", "Temuco", "Iquique"]:
     return origen
 for asientos in venta["R001", "R002", "R003", "R004","R005", "R006"]:
     return asientos
       


def busqueda_codigo(codigo):
 for codigo in recorridos:
     if codigo == "s":
         codigo[recorridos] = True
     else:
         codigo[recorridos] = False
 
def actualizar_precio(codigo, nuevo_precio):
    busqueda_codigo(codigo)
    if  nuevo_precio == busqueda_codigo:
        print("El codigo fue actualizado")
    else:
        print("EL codigo no existe")
     

def tipo_bus(bus):
    return (bus.str["normal", "cama", "semi-cama"])
    
def servicio(servicio):
    return servicio(["dia", "noche"])
    
def precio_bus(precio):
    return(precio > 0)



def tiene_wifi(wifi):
    for wifi in recorridos:
        if wifi[servicio]:
            wifi[servicio] = True
        else:
            wifi[servicio] = False

def agregar_recorridos(origen, destino, distancia, tipo_bus, precio,):
    origen == input("Ingresa la ciudad de origen")
    if not asientos_origen(origen):
        print("origen no registrado o invalido")
        return
    destino == input("Ingrese el destino")
    try:
        precio = int(input("Ingrese el precio del recorrido"))
        if not precio_bus(precio):
            raise ValueError
    except ValueError:
        print("Precio no registrado, invalido")
    
    try: 
        distancia[recorridos[1]]
        if distancia > 0:
         return 
    except ValueError:
        print("Recorrido no existe")
    
    

    tipo_bus == input("Ingrese codigo de recorido")
    input("ingrese origen")
    input("Ingrese destino")
    int(input("Ingrese distancia(km)"))
    input("Ingrese tipo (normal/semi-cama/cama)")
    input("Ingrese servicio (dia/noche)")
    input("Tiene wifi?s/n")
    input("Ingrese precio")
    input("ingrese asientos")
    
    print("Recorrido agregado")

def eliminar_recorrido():
    agregar_recorridos.pop[recorridos]

    
    
    


while True:
    menu()
    opc = leeropc()
    if opc == 1:
        ciudad = str(input("ingrese la ciudad de origen"))
        totalSantiago = 20 + 12
        Laserena = 35
        Temuco = 8
        if ciudad.strip == "Santiago" or "SANTIAGO":
            print(f"El total de asientos disponibles es {totalSantiago}")
        elif ciudad.strip == "LA SERENA" or "La serena":
            print(f"El total de asientos disponibles es {Laserena}")
        elif ciudad.strip == "Temuco" or "TEMUCO":
            print(f"El total de asientos disponibles es {Temuco}")
        
    elif opc == 2:
        try:
         precio = int(input("Ingrese precio minimo: "))
         precio2 = int(input("Ingrese precio maximo:"))
        
         if precio == str:
             raise ValueError
        except ValueError: 
            print("Debe ingresar Valores enteros")

    elif opc ==3:
        codigo = input("Ingrese el codigo del recorrido")
        precio = int(input("Ingrese nuevo precio"))
        if codigo == True:
            input("¿Desea actualizar el codigo?s/n")
            actualizar_precio()

        else:
            print("El codigo no existe")

    elif opc == 4:
         agregar_recorridos()


    elif opc == 5:
        eliminar_recorrido()
    elif opc == 6:
        print("Programa finalizado")
        break




