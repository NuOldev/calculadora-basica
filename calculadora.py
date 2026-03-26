""" Etapa 1 (Calculadora Avanzada):

* Agregar una nueva función raiz_cuadrada().
* Dentro de raiz_cuadrada() validar que no se reciban números negativos.
* Agregar la lógica necesaria para la raíz cuadrada.
* Agregar la recopilación de operaciones para agregarlas a una historial.
* El historial inicial solo puede ser consultado cuando se está dentro del uso de la calculadora.
* Borrar el historial cuando se sale de la calculadora.

INICIO
    MIENTRAS usuario quiera continuar:
        MOSTRAR menú de operaciones (nueva operación "raíz cuadrada")
        PEDIR elección
        VALIDAR elección (si no válida, pedir de nuevo o mostrar error)
        PEDIR dos números
        CONVERTIR + VALIDAR números (validar que no haya números negativo si la operación elegida es raíz cuadrada)
        SEGÚN la elección:
            LLAMAR a función correspondiente
        GUARDAR la operación en un archivo temporal para mostrar mientra se usa la calculadora
        MOSTRAR resultado
        PREGUTAR por otra operación
    FINALIZAR MIENTRAS
FIN despedida

* NOTA: esta etapa comienza con el trabajo previo de la calculadora básica que comprende las funciones sumar()
* restar(), multiplicar(), y dividir() como operaciones que el usuario puede elegir para trabajar,
* cuenta también con las funciones elegir_operacion() para la interacción con el usuario y este pueda elegir * que operación realizar, así como validar_numeros() que toma como parametros los argumentos que recibe del * * bloque principal y que las funciones de operaciones reciban los parametros correctos para trabajar.
"""

def calculadora():
    """Coordina el flujo de trabajo de la calculadora.
    
    Returns:
        text: Despedida al usuario.
    """
    
    print()
    print(">>>>> Calculadora Avanzada <<<<<\n")

    def elegir_operacion():
        """Permite elegir una operación.
        
        Returns:
            int: Un número de una lista que permite hacer un tipo específico de operación.

        Raises:
            ValueError: Si la opción elegida no es válida.
        """

        while True:

            usuario = input("Elige la operación: 1.Sumar 2.Restar 3.Multiplicar 4.Dividir 5.Raiz Cuadrada 6.Mostrar Historial: ")

            try:
                
                operaciones = [1, 2, 3, 4, 5, 6]

                opcion = int(usuario)

                if opcion in operaciones:
                    return opcion
                else:
                    print("Opción inválida")
            
            # relanzamiento o propagación de excepción
            except ValueError:
                raise ValueError("Error: Introduce solo números.")
        
    def pedir_numeros_por_operacion(opcion):
        """Pide la cantidad de números según la operación elegida.
        
        Args:
            int: entre un rango de 1-5

        Returns:
            tuple[str, str] or str: Dos números como string, o uno solo.
        """

        if opcion in range(1,5):
            entrada1 = input("Número 1: ")
            entrada2 = input("Número 2: ")
            return entrada1, entrada2
        elif opcion == 5:
            entrada = input("Número: ")
            return entrada
        
    def validar_numeros(num1, num2=None):
        """Valida los números ingresados por el usuario.
        
        Args: 
            num1 (int o float): primer número
            num2 (int o float): segundo número

        Returns:
            tuple[float, float] or float: Dos números decimales o uno solo.

        Raises:
            ValueError: Si el dato ingresado no es válido.
        """

        try: 
            num1_float = float(num1)            
            if num2 is not None: # Si la función si está recibiendo un parámetro
                num2_float = float(num2) # conviertelo
                return num1_float, num2_float # retorna ambos
            return num1_float # o solo retorna el primero

        except ValueError:
            raise ValueError("Tipo de dato incorrecto, ingresa solo números.")
            
    def sumar(num1, num2):
        """Suma dos números enteros.

        Args:
            num1 (int o float): Primer número.
            num2 (int o float): Segundo número.

        Returns:
            int or float: el resultado de la operación.

        Raises:
            TypeError: Si alguno de los argumentos no es un número (int, float).
        """

        return num1 + num2

    def restar(num1, num2):
        """Resta dos numeros.
        
        Args:
            num1 (int o float): Primer número.
            num2 (int o float): Segundo número.

        Returns:
            int or float: el resultado de la operación.

        Raises:
            TypeError: Si alguno de los argumentos no es un número (int, float).
        """

        return num1 - num2

    def multiplicar(num1, num2):
        """multiplica dos números enteros.

        Args:
            num1 (int o float): Primer número.
            num2 (int o float): Segundo número.

        Returns:
            int or float: el resultado de la operación.

        Raises:
            TypeError: Si alguno de los argumentos no es un número (int, float).
        """

        return num1 * num2

    def dividir(num1, num2):
        """Divide dos números enteros.

        Args:
            num1 (int o float): Primer número.
            num2 (int o float): Segundo número.

        Returns:
            int or float: el resultado de la operación.

        Raises:
            TypeError: Si alguno de los argumentos no es un número (int, float).
        """

        if num2 == 0:
            raise ValueError("No se puede dividir entre  cero (0)")

        return num1 / num2

    def raiz_cuadrada(numero):
        """Obtiene la raíz cuadrada de un número.
        
        Args:
            float: Un número decimal positivo

        Returns:
            float: El resultado de la operación.

        Raises:
            ValueError: Si el argumento recibido es negativo.
        """

        if numero < 0:
            raise ValueError("No se puede obtener raiz cuadrada de números negativos.")
        
        return numero ** 0.5

    historial = []

    while True:

        try:
    
            operacion = elegir_operacion()

            if operacion in [1,2,3,4]:
                val1, val2 = pedir_numeros_por_operacion(operacion)
                num1, num2 = validar_numeros(val1, val2)
            elif operacion == 6:
                print(historial)
                continue
            else:
                val = pedir_numeros_por_operacion(operacion)
                num = validar_numeros(val)

            if operacion == 1:
                resultado = sumar(num1, num2)
                historial.append(f"{num1} + {num2} = {resultado}")
            elif operacion == 2:
                resultado = restar(num1, num2)
                historial.append(f"{num1} - {num2} = {resultado}")
            elif operacion == 3:
                resultado = multiplicar(num1, num2)
                historial.append(f"{num1} * {num2} = {resultado}")
            elif operacion == 4:
                resultado = dividir(num1, num2)
                historial.append(f"{num1} / {num2} = {resultado}")
            elif operacion == 5:
                resultado = raiz_cuadrada(num)
                historial.append(f"√{num} = {resultado}")

            print(f"El resultado es {resultado:.4}")

        except ValueError as e:
            print(e)

        except TypeError as e:
            print(f"Error interno: {e}")
                
        nuevamente = input("Desea hacer otra operación (Y/N): ").lower()
        opciones = ["si", "yes", "sí", "y"]

        if nuevamente in opciones:
            continue
        else:
            break
        
    return "Adiós"


print(calculadora())
