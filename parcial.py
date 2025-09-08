class Producto:
    def __init__(self, nombre, precio, categoria):
        self.nombre = nombre
        self.precio = precio
        self.categoria = categoria
        self.cantidad_vendida = 0
        self.ingresos_totales = 0.0
    
    def registrar_venta(self, cantidad):
        """Registra una venta de este producto"""
        self.cantidad_vendida += cantidad
        self.ingresos_totales += self.precio * cantidad
    
    def __str__(self):
        return f"{self.nombre} - ${self.precio:.2f} - Vendidos: {self.cantidad_vendida} - Ingresos: ${self.ingresos_totales:.2f}"



class Venta:
    def __init__(self, id_venta, fecha):
        self.id_venta = id_venta
        self.fecha = fecha
        self.productos_vendidos = {}  # {producto: cantidad}
    
    def agregar_producto(self, producto, cantidad):
        """Agrega un producto a la venta"""
        if producto in self.productos_vendidos:
            self.productos_vendidos[producto] += cantidad
        else:
            self.productos_vendidos[producto] = cantidad
        
        
        producto.registrar_venta(cantidad)
    
    def calcular_total(self):
        """Calcula el total de la venta"""
        total = 0.0
        for producto, cantidad in self.productos_vendidos.items():
            total += producto.precio * cantidad
        return total
    
    def __str__(self):
        venta_str = f"Venta #{self.id_venta} - Fecha: {self.fecha}\n"
        for producto, cantidad in self.productos_vendidos.items():
            venta_str += f"  {producto.nombre}: {cantidad} x ${producto.precio:.2f} = ${producto.precio * cantidad:.2f}\n"
        venta_str += f"Total: ${self.calcular_total():.2f}\n"
        return venta_str



class GestorVentas:
    def __init__(self):
        self.ventas = []
        self.productos = {}
        self.contador_ventas = 1
        # Agregar algunos productos de ejemplo
        self.registrar_producto("pera", 0.50, "Frutas")
        self.registrar_producto("uvas", 0.30, "Frutas")
        self.registrar_producto("papa", 1.20, "Verduras")
        self.registrar_producto("wiskil", 0.80, "Verduras")
        self.registrar_producto("Pollo", 5.00, "Carnes")
    
    def registrar_producto(self, nombre, precio, categoria):
        """Registra un nuevo producto en el sistema"""
        if nombre in self.productos:
            print("¡El producto ya existe!")
            return None
        
        producto = Producto(nombre, precio, categoria)
        self.productos[nombre] = producto
        print(f"Producto '{nombre}' registrado exitosamente.")
        return producto
    
    def realizar_venta(self, fecha):
        """Crea una nueva venta"""
        venta = Venta(self.contador_ventas, fecha)
        self.contador_ventas += 1
        
        print("\n--- REALIZAR COMPRA ---")
        print("A continuación, agregue los productos que desea comprar:")
        
        while True:
            print("\nProductos disponibles:")
            for i, (nombre, producto) in enumerate(self.productos.items(), 1):
                print(f"{i}. {nombre} - ${producto.precio:.2f}")
            
            try:
                opcion = input("\nSeleccione el número del producto (o 'fin' para terminar): ")
                if opcion.lower() == 'fin':
                    break
                
                opcion_num = int(opcion)
                if opcion_num < 1 or opcion_num > len(self.productos):
                    print("¡Opción no válida!")
                    continue
                
                producto_nombre = list(self.productos.keys())[opcion_num - 1]
                producto = self.productos[producto_nombre]
                
                cantidad = int(input(f"Ingrese la cantidad de {producto_nombre} que desea comprar: "))
                if cantidad <= 0:
                    print("La cantidad debe ser mayor a cero.")
                    continue
                
                venta.agregar_producto(producto, cantidad)
                print(f" {cantidad} {producto_nombre} agregado(s) a su compra.")
                
             
                print(f"\nResumen parcial de compra: ${venta.calcular_total():.2f}")
                
            except (ValueError, IndexError):
                print("Por favor, ingrese un número válido.")
        
        if venta.productos_vendidos:
            self.ventas.append(venta)
            print(f"\n🎉 ¡Compra finalizada! Venta #{venta.id_venta} registrada exitosamente.")
            print(venta)
        else:
            print("Compra cancelada. No se agregaron productos.")
            self.contador_ventas -= 1
        
        return venta
    
    def mostrar_resumen_ventas(self):
        """Muestra un resumen de todas las ventas"""
        if not self.ventas:
            print("No hay ventas registradas.")
            return
        
        print("\n--- RESUMEN DE VENTAS ---")
        total_general = 0.0
        for venta in self.ventas:
            print(venta)
            total_general += venta.calcular_total()
        
        print(f"INGRESOS TOTALES: ${total_general:.2f}")
    
    def mostrar_productos_por_ingresos(self):
        """Muestra los productos ordenados por ingresos generados"""
        if not self.productos:
            print("No hay productos registrados.")
            return
        
        productos_ordenados = sorted(
            self.productos.values(), 
            key=lambda p: p.ingresos_totales, 
            reverse=True
        )
        
        print("\n--- PRODUCTOS POR INGRESOS ---")
        for i, producto in enumerate(productos_ordenados, 1):
            print(f"{i}. {producto}")
    
    def mostrar_productos_por_cantidad(self):
        """Muestra los productos ordenados por cantidad vendida"""
        if not self.productos:
            print("No hay productos registrados.")
            return
        
        productos_ordenados = sorted(
            self.productos.values(), 
            key=lambda p: p.cantidad_vendida, 
            reverse=True
        )
        
        print("\n--- PRODUCTOS POR CANTIDAD VENDIDA ---")
        for i, producto in enumerate(productos_ordenados, 1):
            print(f"{i}. {producto}")
    
    def agregar_nuevo_producto(self):
        """Permite al usuario agregar un nuevo producto al sistema"""
        print("\n--- AGREGAR NUEVO PRODUCTO ---")
        nombre = input("Nombre del producto: ")
        
        if nombre in self.productos:
            print("¡Este producto ya existe!")
            return
        
        try:
            precio = float(input("Precio del producto: "))
            if precio <= 0:
                print("El precio debe ser mayor a cero.")
                return
                
            categoria = input("Categoría del producto: ")
            self.registrar_producto(nombre, precio, categoria)
            
        except ValueError:
            print("Por favor, ingrese un precio válido.")



def main():
    gestor = GestorVentas()
    
    print("🛒 BIENVENIDO/A AL SISTEMA DE GESTIÓN DE VENTAS 🛒")
    print("Este sistema le ayudará a gestionar las ventas de su negocio.")
    
    while True:
        print("\n" + "="*50)
        print("MENÚ PRINCIPAL")
        print("="*50)
        print("1. Realizar una compra")
        print("2. Agregar nuevo producto")
        print("3. Mostrar resumen de ventas")
        print("4. Mostrar productos por ingresos")
        print("5. Mostrar productos por cantidad vendida")
        print("6. Salir")
        
        opcion = input("\nSeleccione una opción: ")
        
        if opcion == "1":
            print("\n--- REALIZAR COMPRA ---")
            fecha = input("Ingrese la fecha de hoy (ej: 2023-10-15): ")
            if not fecha:
                fecha = "2023-10-15"  
            gestor.realizar_venta(fecha)
        
        elif opcion == "2":
            gestor.agregar_nuevo_producto()
        
        elif opcion == "3":
            gestor.mostrar_resumen_ventas()
        
        elif opcion == "4":
            gestor.mostrar_productos_por_ingresos()
        
        elif opcion == "5":
            gestor.mostrar_productos_por_cantidad()
        
        elif opcion == "6":
            print("¡Gracias por usar el sistema! Hasta pronto. ")
            break
        
        else:
            print("Opción no válida. Por favor, intente de nuevo.")
            
        
        input("\nPresione Enter para continuar...")

if __name__ == "__main__":
    main()
