from modelo.producto import Producto
from modelo.inventario import Inventario


def separador(titulo):
    print(f"\n{'─' * 55}")
    print(f"  {titulo}")
    print(f"{'─' * 55}")


def main():
    inv = Inventario()

    separador("1. Agregar productos al inventario")
    p1 = Producto(codigo="ESF-001", nombre="Esferografico azul",    precio=0.35, stock=100)
    p2 = Producto(codigo="CUA-002", nombre="Cuaderno universitario", precio=1.80, stock=50)
    p3 = Producto(codigo="REG-003", nombre="Regla 30 cm",            precio=0.75, stock=30)
    inv.agregar_producto(p1)
    inv.agregar_producto(p2)
    inv.agregar_producto(p3)

    separador("2. Aumentar stock — llega mercancia de cuadernos (+20)")
    inv.actualizar_stock("CUA-002", +20)

    separador("3. Despachar stock — salida de esferograficos (-35)")
    inv.actualizar_stock("ESF-001", -35)

    separador("4. Stock final — consulta individual")
    for codigo in ("ESF-001", "CUA-002", "REG-003"):
        print(f"  {codigo}: {inv.consultar_stock(codigo)} unidades disponibles")

    separador("5. Listado completo del inventario")
    inv.listar_productos()

    separador("6. Intento de descontar mas stock del disponible (debe fallar)")
    try:
        print("  Intentando descontar 200 reglas (solo hay 30)...")
        inv.actualizar_stock("REG-003", -200)
    except ValueError as e:
        print(f"  Operacion rechazada: {e}")

    separador("7. Consulta con codigo inexistente (debe fallar)")
    try:
        inv.consultar_stock("XXX-999")
    except KeyError as e:
        print(f"  Producto no encontrado: {e}")

    print(f"\n{'=' * 55}")
    print(f"  Fin de la demostracion. {inv}")
    print(f"{'=' * 55}\n")


if __name__ == "__main__":
    main()
