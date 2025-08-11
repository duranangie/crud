from src.crud import crear_productos,actualizar_producto,eliminar_productos,listar_productos

def main():
    while True:
        print("\n📌 CRUD Cafetería")
        print("1. Agregar producto")
        print("2. Listar productos")
        print("3. Actualizar producto")
        print("4. Eliminar producto")
        print("5. Salir")
        opcion = input("ingresa la opcion: ")

        if opcion == "1":
            crear_productos()
        elif opcion =='2':
            listar_productos()
        elif opcion =='3':
            actualizar_producto()
        elif opcion == '4':
            eliminar_productos()
        elif opcion == '5':
            break
        else:
            print("datos no encontrado")
        

if __name__ == '__main__':
    main()