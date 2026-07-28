import random
import pandas as pd
from faker import Faker

def generar_resenas_excel(nombre_archivo="resenas_productos_50k.xlsx", num_filas=50000):
    print(f"Generando {num_filas} registros en español...")
    fake = Faker("es_ES")

    productos_cat = [
        "Audífonos Bluetooth Wireless", "Smartphone Pro Max 256GB",
        "Laptop Gamer 15.6''", "Reloj Inteligente Sport", "Cámara Digital 4K"
    ]

    plantillas = [
        "Excelente producto, superó mis expectativas.",
        "Llegó a tiempo y en perfecto estado. Muy recomendado.",
        "La aplicación se cierra inesperadamente cada vez que intento subir una foto.",
        "No me gustó la calidad del producto, esperaba más.",
        "Pésimo servicio de entrega, llegó dañado."
    ]

    data = []
    for _ in range(num_filas):
        resena = "" if random.random() < 0.25 else f"{random.choice(plantillas)} {fake.sentence(nb_words=6)}"
        data.append({
            "id_cliente": fake.uuid4()[:8].upper(),
            "cliente": fake.name(),
            "ciudad": fake.city(),
            "producto": random.choice(productos_cat),
            "reseña": resena,
        })

    df = pd.DataFrame(data)
    df.to_excel(nombre_archivo, index=False, engine="openpyxl")
    print(f"¡Archivo generado con éxito: {nombre_archivo}!")

if __name__ == "__main__":
    generar_resenas_excel()