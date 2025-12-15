import feedparser
import pandas as pd
import time

# --- CONFIGURACIÓN DE FUENTES (VERIFICADAS) ---
URLS_FUENTES = [
    "https://www.space.com/feeds/all",                            # La más activa
    "https://www.universetoday.com/feed/",                        # Excelente volumen y fotos
    "https://www.sciencedaily.com/rss/space_time/astronomy.xml",    # Ciencia pura
    "https://www.sciencedaily.com/rss/space_time/space_exploration.xml",
    "https://www.eurekalert.org/rss/space_planetary.xml"          # Notas de prensa oficiales
]

META_ARTICULOS = 100  # Objetivo: 100 fichas mínimo
# ---------------------

items = []
ids_vistos = set() # Para evitar duplicados

print(f"🚀 Iniciando recolección de Artículos de Astronomía...")
print(f"🎯 Objetivo: {META_ARTICULOS} artículos.")

for rss_url in URLS_FUENTES:
    if len(items) >= META_ARTICULOS:
        break

    print(f"📡 Leyendo fuente: {rss_url} ...")
    try:
        feed = feedparser.parse(rss_url)
    except Exception as e:
        print(f"   ⚠️ Error de conexión: {e}")
        continue
    
    # Verificamos si el feed ha devuelto datos
    if not feed.entries:
        print(f"   ⚠️ Fuente vacía o ilegible. Saltando...")
        continue

    print(f"   -> Encontradas {len(feed.entries)} entradas.")

    for entry in feed.entries:
        if len(items) >= META_ARTICULOS:
            break

        # Evitar duplicados por enlace
        if entry.link in ids_vistos:
            continue

        # --- EXTRACCIÓN DE IMAGEN ---
        imagen = ""
        
        # 1. Media Content (Estándar MRSS)
        if 'media_content' in entry:
            for media in entry.media_content:
                # Priorizar imagen y medium/large
                if 'image' in media.get('type', '') or media.get('medium') == 'image':
                    imagen = media.get('url')
                    break
        
        # 2. Media Thumbnail (Algunos feeds usan esto)
        if not imagen and 'media_thumbnail' in entry:
            imagen = entry.media_thumbnail[0]['url']
            
        # 3. Enlaces adjuntos (Enclosures)
        if not imagen and 'links' in entry:
            for l in entry.links:
                if l['type'].startswith('image'):
                    imagen = l['href']
                    break
        
        # 4. Truco para Universe Today (la imagen suele estar en el HTML del summary)
        if not imagen and 'summary' in entry and '<img' in entry.summary:
            try:
                # Extracción bruta de la src de la primera imagen
                start = entry.summary.find('src="') + 5
                end = entry.summary.find('"', start)
                if start > 5 and end > start:
                    imagen = entry.summary[start:end]
            except:
                pass

        # Imagen por defecto si todo falla (Foto bonita del espacio)
        if not imagen:
            imagen = "https://images.unsplash.com/photo-1444703686981-a3abbc4d4fe3?q=80&w=1080" 

        # --- LIMPIEZA DE RESUMEN ---
        resumen = entry.summary if 'summary' in entry else entry.title
        # Limpieza básica de HTML para que no quede feo en Omeka
        clean_resumen = resumen.replace('<p>', '').replace('</p>', '').split('<div')[0].split('<img')[0]
        if len(clean_resumen) > 300: # Recortar si es muy largo
            clean_resumen = clean_resumen[:300] + "..."

        items.append({
            'dcterms:title': entry.title,
            'dcterms:description': clean_resumen,
            'dcterms:date': entry.published if 'published' in entry else "",
            'dcterms:source': feed.feed.title if 'title' in feed.feed else "Astronomy Feed",
            'dcterms:identifier': entry.link,   # ENLACE AL ARTÍCULO ORIGINAL
            'media_url': imagen,                # PORTADA
            'dcterms:type': 'Article',          # TIPO FORZADO A ARTÍCULO
            'dcterms:subject': 'Astronomy & Space'
        })
        
        ids_vistos.add(entry.link)

    print(f"   📊 Total acumulado: {len(items)} artículos.")

# Guardamos
df = pd.DataFrame(items)

# Reordenamos columnas para asegurar el orden en Omeka
cols = ['dcterms:title', 'dcterms:description', 'dcterms:date', 'dcterms:source', 'dcterms:identifier', 'media_url', 'dcterms:type', 'dcterms:subject']
for c in cols:
    if c not in df.columns:
        df[c] = ""
df = df.reindex(columns=cols)

archivo_salida = 'articulos_astronomia_final.csv'
df.to_csv(archivo_salida, index=False)
print("-" * 30)
print(f"✅ ¡ÉXITO! Se ha generado '{archivo_salida}' con {len(items)} artículos.")
print("   Recuerda importar marcando 'Automap' y configurando media_url -> URL.")