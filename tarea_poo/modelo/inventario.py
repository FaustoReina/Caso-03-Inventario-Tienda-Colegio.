from modelo.producto import Producto


class Inventario:

    def __init__(self):
        self.__productos = {}

    def agregar_producto(self, producto):
        if producto.codigo in self.__productos:
            raise ValueError(f"Ya existe el codigo '{producto.codigo}'.")
        self.__productos[producto.codigo] = producto
        print(f"  Producto agregado: {producto}")

    def _buscar_producto(self, codigo):
        producto = self.__productos.get(codigo)
        if producto is None:
            raise KeyError(f"No se encontro el codigo '{codigo}'.")
        return producto

    def actualizar_stock(self, codigo, cantidad):
        producto = self._buscar_producto(codigo)
        producto.modificar_stock(cantidad)
        accion = "ingresaron" if cantidad > 0 else "despacharon"
        print(f"  Se {accion} {abs(cantidad)} uds. de '{producto.nombre}'. Stock: {producto.stock}")

    def consultar_stock(self, codigo):
        return self._buscar_producto(codigo).stock

    def listar_productos(self):
        for producto in self.__productos.values():
            print(f"  - {producto}")

    def __len__(self):
        return len(self.__productos)

    def __str__(self):
        return f"Inventario con {len(self)} producto(s)."
