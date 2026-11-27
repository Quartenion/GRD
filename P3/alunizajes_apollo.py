import csv

# Datos manuales de las coordenadas de alunizaje
misiones = [
    {
        "title": "Apollo 11 Landing Site (Mare Tranquillitatis)",
        "description": "First human landing on the Moon. Neil Armstrong and Buzz Aldrin.",
        "date": "1969-07-20",
        "lat": 0.6740,
        "lon": 23.4729,
        "identifier": "NASA-AP11-LZ",
        "source": "NASA/Google Moon",
        "subject": "Moon Landing|Apollo Program",
        "media_url": "https://upload.wikimedia.org/wikipedia/commons/9/98/Aldrin_Apollo_11_original.jpg" 
    },
    {
        "title": "Apollo 12 Landing Site (Oceanus Procellarum)",
        "description": "Precision landing near Surveyor 3 probe.",
        "date": "1969-11-19",
        "lat": -3.0124,
        "lon": -23.4216,
        "identifier": "NASA-AP12-LZ",
        "source": "NASA",
        "subject": "Moon Landing|Apollo Program",
        "media_url": "https://images-assets.nasa.gov/image/AS12-47-6925/AS12-47-6925~orig.jpg"
    },
    {
        "title": "Apollo 14 Landing Site (Fra Mauro)",
        "description": "Mission to the Fra Mauro highlands.",
        "date": "1971-02-05",
        "lat": -3.6453,
        "lon": -17.4713,
        "identifier": "NASA-AP14-LZ",
        "source": "NASA",
        "subject": "Moon Landing|Apollo Program",
        "media_url": "https://www.nasa.gov/wp-content/uploads/2015/05/as14-66-9277.jpg"
    },
    {
        "title": "Apollo 15 Landing Site (Hadley-Apennine)",
        "description": "First mission with the Lunar Roving Vehicle.",
        "date": "1971-07-30",
        "lat": 26.1322,
        "lon": 3.6339,
        "identifier": "NASA-AP15-LZ",
        "source": "NASA",
        "subject": "Moon Landing|Apollo Program",
        "media_url": "https://upload.wikimedia.org/wikipedia/commons/a/a0/Apollo_15_flag%2C_rover%2C_LM%2C_Irwin.jpg"
    },
    {
        "title": "Apollo 16 Landing Site (Descartes Highlands)",
        "description": "Exploration of the lunar highlands.",
        "date": "1972-04-21",
        "lat": -8.9730,
        "lon": 15.4986,
        "identifier": "NASA-AP16-LZ",
        "source": "NASA",
        "subject": "Moon Landing|Apollo Program",
        "media_url": "https://upload.wikimedia.org/wikipedia/commons/e/e4/Apollo_16_John_Young_jump.jpg"
    },
    {
        "title": "Apollo 17 Landing Site (Taurus-Littrow)",
        "description": "Final manned lunar landing mission.",
        "date": "1972-12-11",
        "lat": 20.1908,
        "lon": 30.7717,
        "identifier": "NASA-AP17-LZ",
        "source": "NASA",
        "subject": "Moon Landing|Apollo Program",
        "media_url": "https://upload.wikimedia.org/wikipedia/commons/c/cb/The_Blue_Marble_%28remastered%29.jpg"
    }
]

print("🌑 Generando datos de coordenadas lunares...")

archivo = 'coordenadas_apollo.csv'
columnas = misiones[0].keys() # Obtener nombres de columnas automáticamente

with open(archivo, 'w', newline='', encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames=columnas, quoting=csv.QUOTE_ALL)
    writer.writeheader()
    writer.writerows(misiones)

print(f"✅ Archivo '{archivo}' creado correctamente.")
print("   -> Ahora súbelo a Omeka S y asigna 'lat' y 'lon' en la pestaña Mapping.")
