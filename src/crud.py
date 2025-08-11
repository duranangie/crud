import json
import os 
from dotenv import load_dotenv # type: ignore

load_dotenv()

DATA_FILE = os.getenv('DATA')

print(DATA_FILE)

#Función para cargar datos
def cargar_datos():
    if not os.path.exists(DATA_FILE):
        return[]
    with open(DATA_FILE,'r',encoding='utf-8') as file:
        data = json.load(file)
        return data

#Función para guardar datos
def guardar_datos(datos):
    with open(DATA_FILE,'w',encoding='utf-8') as file:
        data = json.dump(datos,file,indent=4)
        return data

# crear los productos

def crear_productos():
    productos = cargar_datos()
    nombre = input("Nombre del producto")
    precio = float(input("precio del producto "))
    categoria = input("Categoria (Bebida, Postre, Snack)")
    producto = {
        "id" : len(productos) + 1,
        "nombre" : nombre,
        'precio' : precio,
        'categoria':categoria

    }

    productos.append(producto)
    guardar_datos(productos)
    print("producto guardado")


def listar_productos():
    productos = cargar_datos()

    if not productos:
        print("no hay productos en la lista")

    else:
        print('lista')
        for i in productos:
            print(f"id {i['id']} | nombre{i['nombre']} | precio{i['precio']} | categoria{i['categoria']}")



def actualizar_producto():
    productos = cargar_datos()
    listar_productos()
    try:
        prod_id = int(input("ingrese el id del producto: "))
        for p in productos:
            if p['id'] == prod_id:
                p['nombre'] = input("ingresa el nombre")  or p['nombre']
                p['precio'] = float(input("ingresa el precio: ")) or p['precio']
                p['categoria'] = input("ingresa la categoria: ") or p['categoria']

                guardar_datos(productos)
                print("guardar productos")
                return
            
        print("el producto no se encontro")
    except ValueError:
        print("ID es invalido")

def eliminar_productos():
    productos = cargar_datos()
    listar_productos()

    try:
        product_id = int(input("ingrese el id del producto que desea eliminar "))
        productos = [p for p in productos if p['id'] != product_id]
        guardar_datos(productos)
        print("ID ELIMINADO")
    except ValueError:
        print('ID no encontrado')
    
