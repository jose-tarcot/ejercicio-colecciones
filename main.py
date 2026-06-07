inventario = {}
 
print("--- SISTEMA DE INVENTARIO DE LA FERRETERÍA ---")
 
inventario["Martillo"] = 4.50
inventario["Tornillos"] = 0.80
inventario["Taladro"] = 35.00
inventario["Llave inglesa"] = 7.20
 
print(f"Se han registrado {len(inventario)} productos.")
print("\nLista de productos en percha:")
for producto, precio in inventario.items():
    print(f"* {producto}: ${precio:.2f}")
 
buscar = "Taladro"
if buscar in inventario:
    print(f"\nBÚSQUEDA: El precio de '{buscar}' es ${inventario[buscar]:.2f}")
 
eliminar = "Tornillos"
if eliminar in inventario:
    del inventario[eliminar]
    print(f"\nAVISO: Se ha eliminado '{eliminar}' del inventario por falta de stock.")
 
print(f"\nInventario actualizado ({len(inventario)} productos):")
for p, v in inventario.items():
    print(f"- {p}: ${v:.2f}")
