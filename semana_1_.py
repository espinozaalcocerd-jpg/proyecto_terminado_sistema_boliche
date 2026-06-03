#proyecto final
#sistema de control de acceso y ventas para un boliche
#=========================
#SISTEMA DE ACCESO
#=========================
usuario_registrado =""
clave_registrada =""
while True:
    print("\n===== BIENVENIDO AL BOLICHE ECLIPSE =====")
    print("1. Registrarse")
    print("2. Iniciar sesion")
    print("3. Salir")
    opcion_acceso =input("selecione una opcion:").strip()
    if opcion_acceso =="1":
        usuario_registrado= input("crear usuario:").strip().lower()
        clave_registrada=input("crear contraseña:").strip()
        print("✅ usuario registrado correctamente")
    elif opcion_acceso == "2":
        if usuario_registrado =="":
            print("❌ primero debe registrarse")
            continue
        usuario = input("usuario:").strip().lower()
        clave =input ("contraseña:").strip()
        if usuario== usuario_registrado and clave == clave_registrada:
            print("✅ acceso permitido")
            break
        else:
            print("❌ usuario o contraseña incorrectos")
    elif opcion_acceso == "3":
        print("programa finalizado")
        exti()
    else:
        print("❌ opcion invalida")
# =========================
#VARIABLES DEL SISTEMA
# =========================
nombre_boliche="Eclipse"
#lista de clientes registrados
clientes = [] 
#cantidad de total de entradas
total_entradas= 0
#dinero recaudado
total_recaudado = 0
#precio por entrada
PRECIO_ENTRADA = 30
# =============================
# MENU PRINCIPAL
# =============================
while True:
    print("\n=====SISTEMA DE CONTROL DE BOLICHES =====")
    print("1. Registrar entrada")
    print("2. Agregar entradas")
    print("3. Ver informacion")
    print("4. modificar nombre del boliche")
    print("5.salir")
    opcion = input("seleccione una opcion :").strip()
    #REGISTRAR CLIENTE
    if opcion == "1":
       print("\n---REGISTRAR ENTRADA---")
       nombre =input("nombre: ")
       edad = int(input("edad: "))
       if edad <18:
          print("❌ Menor de edad. No puede ingresar")
       else:
           clientes.append(nombre)
           total_entradas += 1
           total_recaudado +=PRECIO_ENTRADA
           print (f"✅ {nombre} registrado. ") 
    # AGREGAR MAS ENTRADAS
    elif opcion == "2":
        print("\n--- AGREGAR ENTRADAS--- ")
        cantidad =int(input("¿cuantas entradas desea agregar?: "))
        if cantidad > 0:
            total_entradas += cantidad 
            total_recaudado += cantidad * PRECIO_ENTRADA
            print(f"✅ se agregaron {cantidad}entrdas.Total ${cantidad* PRECIO_ENTRADA}")
        else:
            print ("❌ cantidad invalida")
    #VER INFORMACION
    elif opcion == "3":
            print("\n---VER INFORMACION---")
            print(f"Boliche:{nombre_boliche}")
            print(f"Total recaudado: $¨{total_recaudado}")
            print(f"lista de clientes Registrados: ({len(clientes)}):")
            
#MODIFICAR NOMBRE DEL BOLICHE
    elif opcion == "4":
            print("\n---MODIFICAR NOMBRE DEL BOLICHE---")
            texto_viejo = input("texto a remplazar:")
            texto_nuevo = input("nuevo texto:")
            nombre_boliche =nombre_boliche.replace(
                texto_viejo,
                texto_nuevo
            )
            print("✅ nombre actualizado")
            print("nuevo nombre:", nombre_boliche)
#SALIR
    elif opcion =="5":
        print("cerrando sistema...")
        break
    else:
            print("❌ opcio  incorrecta")   
       
     
