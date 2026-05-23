class Producto:

    def __init__(self, codigo, nombre, precio, stock=0):
        self.__codigo = codigo
        self.__nombre = nombre
        self.__precio = precio
        self.__stock = stock

    @property
    def codigo(self): return self.__codigo

    @property
    def nombre(self): return self.__nombre

    @property
    def precio(self): return self.__precio

    @property
    def stock(self): return self.__stock

    def hay_stock(self, cantidad):
        return self.__stock >= cantidad

    def modificar_stock(self, cantidad):
        nuevo = self.__stock + cantidad
        if nuevo < 0:
            raise ValueError(
                f"Stock insuficiente para '{self.__nombre}'. "
                f"Disponible: {self.__stock}, solicitado: {abs(cantidad)}."
            )
        self.__stock = nuevo

    def __str__(self):
        return f"[{self.__codigo}] {self.__nombre} | Precio: {self.__precio} | Stock: {self.__stock} uds."
