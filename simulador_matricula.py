valor_credito = 159000


descuento_estrato = {
    1: 0.15,
    2: 0.15,
    3: 0.10,
    4: 0.10,
    5: 0.05,
    6: 0.05,
}


descuento_electoral = {
    "si": 0.10,
    "no": 0.00,
}


creditos_minimos = 1
creditos_maximos = 21


password = "2046"


def limpiar():
    import os
    os.system("cls" if os.name == "nt" else "clear")


def mostrar_encabezado():
    limpiar()
    print("SIMULADOR DE MATRICULA - UNAD")
    print("Universidad Nacional Abierta y a Distancia")
    print("Estructura de Datos - Codigo: 301305")
    print()

def pantalla_bienvenida():
    mostrar_encabezado()
    print("Bienvenido al simulador de matricula")
    print()

    intentos = 3
    while intentos > 0:
        clave = input("Ingrese la contrasena: ")
        if clave == password:
            print()
            print("Todo correcto")
            input("Presione ENTER para continuar...")
            return True
        else:
            intentos = intentos - 1
            print("Contrasena incorrecta. Intentos restantes:", intentos)
            print()

    print("Acceso bloqueado")
    import sys
    sys.exit()



def pedir_identificacion():
    while True:
        valor = input("Numero de identificacion: ")
        if valor.isdigit() and len(valor) >= 6:
            return valor
        print("Error: debe tener al menos 6 digitos")

def pedir_nombre():
    while True:
        valor = input("Nombre completo: ")
        if len(valor) >= 3:
            return valor
        print("Error: ingrese un nombre valido")

def pedir_creditos():
    while True:
        try:
            valor = int(input("Creditos a matricular (1-21): "))
            if creditos_minimos <= valor <= creditos_maximos:
                return valor
            print("Error: debe estar entre 1 y 21")
        except:
            print("Error: ingrese un numero")

def pedir_estrato():
    while True:
        try:
            valor = int(input("Estrato socioeconomico (1-6): "))
            if valor in descuento_estrato:
                return valor
            print("Error: estrato invalido")
        except:
            print("Error: ingrese un numero")

def pedir_genero():
    while True:
        valor = input("Genero (M/F/O): ").upper()
        if valor == "M":
            return "Masculino"
        elif valor == "F":
            return "Femenino"
        elif valor == "O":
            return "Otro"
        else:
            print("Error: ingrese M, F u O")

def pedir_certificado():
    while True:
        valor = input("Tiene certificado electoral? (si/no): ").lower()
        if valor in descuento_electoral:
            return valor
        print("Error: responda si o no")

def pantalla_datos():
    mostrar_encabezado()
    print("INGRESO DE DATOS DEL ESTUDIANTE")
    print()

    id_est = pedir_identificacion()
    nombre = pedir_nombre()
    creditos = pedir_creditos()
    estrato = pedir_estrato()
    genero = pedir_genero()
    cert = pedir_certificado()

    datos = {
        "id": id_est,
        "nombre": nombre,
        "creditos": creditos,
        "estrato": estrato,
        "genero": genero,
        "certificado": cert
    }

    return datos



def calcular(datos):

    valor_bruto = datos["creditos"] * valor_credito


    desc_estr = descuento_estrato[datos["estrato"]]
    desc_cert = descuento_electoral[datos["certificado"]]


    descuento_total = desc_estr + desc_cert
    valor_descuento = valor_bruto * descuento_total


    valor_a_pagar = valor_bruto - valor_descuento

    resultado = {
        "bruto": valor_bruto,
        "desc_estrato": desc_estr,
        "desc_certificado": desc_cert,
        "total_descuento": descuento_total,
        "valor_descuento": valor_descuento,
        "a_pagar": valor_a_pagar
    }

    return resultado



def formatear(numero):
    return "$ " + "{:,}".format(numero).replace(",", ".")

def mostrar_resultado(datos, resultado):
    mostrar_encabezado()
    print("RESULTADO DE LA SIMULACION")
    print()

    print("DATOS DEL ESTUDIANTE:")
    print("Identificacion:", datos["id"])
    print("Nombre:", datos["nombre"])
    print("Genero:", datos["genero"])
    print("Estrato:", datos["estrato"])
    print("Certificado electoral:", "Si" if datos["certificado"] == "si" else "No")
    print("Creditos:", datos["creditos"])
    print()

    print("RESUMEN ECONOMICO:")
    print("Valor por credito:", formatear(valor_credito))
    print("Valor bruto:", formatear(resultado["bruto"]))
    print()
    print("Descuento por estrato:", int(resultado["desc_estrato"]*100), "%")
    print("Descuento certificado:", int(resultado["desc_certificado"]*100), "%")
    print("Total descuento:", int(resultado["total_descuento"]*100), "%")
    print()
    print("VALOR A PAGAR:", formatear(resultado["a_pagar"]))
    print()
    print("Gracias por usar el simulador")
    print()



def main():

    pantalla_bienvenida()

    while True:

        datos_estudiante = pantalla_datos()


        resultado = calcular(datos_estudiante)


        mostrar_resultado(datos_estudiante, resultado)


        otra = input("Desea realizar otra simulacion? (si/no): ")
        if otra.lower() != "si":
            print("Hasta luego!")
            break


if __name__ == "__main__":
    main()
