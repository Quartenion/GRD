# GRD · Gestión de Recursos Digitales

Prácticas de la asignatura Gestión de Recursos Digitales del Grado en Ingeniería Informática de la Universidad de Granada.

La asignatura va de cómo se describen y se organizan los recursos digitales para que se puedan buscar y reutilizar. Por eso las prácticas empiezan definiendo metadatos con XML y terminan montando un repositorio digital completo con Omeka S.

## Las prácticas

**P1 · XML y DTD.** Un catálogo de videojuegos en XML (`videojuegos.xml`) con su DTD, que define qué información lleva cada juego: título, géneros, plataformas, desarrollador, clasificación, idiomas, etc. La carpeta `ACTIVIDADES/` tiene un ejercicio parecido de clase, para describir artículos de una biblioteca digital.

**P2 · Primeros pasos con Omeka.** Los paquetes de Omeka (3.1 y 3.2) que se usaron para montar la primera colección.

**P3 · Repositorio de astronomía con Omeka S.** Es el proyecto grande de la asignatura: un repositorio digital sobre astronomía. Para llenarlo, en lugar de subir los recursos uno a uno, hay varios scripts en Python que recogen contenido de la NASA, de Internet Archive (vídeos y podcasts) y de colecciones de mapas celestes antiguos, y lo guardan en CSV. Después, esos CSV se importan de golpe con el módulo CSV Import. El repositorio tiene además mapas, visor de imágenes IIIF y navegación por facetas, todo con módulos de Omeka S.

## Documentación

- **[Seminario XML.docx](P%231/Seminario%20XML.docx)** · Mis apuntes del seminario de XML: qué es XML, cuándo usar elementos y cuándo atributos, cómo se valida con DTD, y la lluvia de ideas de metadatos que sirvió de base para el catálogo de videojuegos de la P1.
- **[TUTORIAL_CONFIGURACION.md](P3/TUTORIAL_CONFIGURACION.md)** · La guía paso a paso para montar el Omeka S de la P3 desde cero: dependencias, base de datos, permisos y Apache.
- **[GUIA_RAPIDA.md](P3/GUIA_RAPIDA.md)** · Los comandos más usados del proyecto, para tenerlos a mano.

## Cómo ejecutarlo

### P1 · XML

Para comprobar que el XML cumple su DTD:

```bash
xmllint --noout --valid "P#1/videojuegos.xml"
```

### P3 · Omeka S

**Requisitos:** Linux con Apache (con `mod_rewrite`), PHP 7.4 o superior, MySQL o MariaDB y Composer.

Los pasos detallados están en [`P3/TUTORIAL_CONFIGURACION.md`](P3/TUTORIAL_CONFIGURACION.md) y [`P3/GUIA_RAPIDA.md`](P3/GUIA_RAPIDA.md). En resumen:

1. Copia la carpeta `P3/` al directorio web de Apache, por ejemplo `/var/www/html/P3`.
2. Instala las dependencias de PHP:
   ```bash
   cd /var/www/html/P3
   composer install
   ```
3. Crea la base de datos y el fichero `config/database.ini` con sus credenciales (no está en el repositorio, ya que tiene contraseñas):
   ```ini
   user     = "usuario"
   password = "contraseña"
   dbname   = "omeka"
   host     = "localhost"
   ```
   Si quieres partir de los datos del proyecto, importa el volcado que hay en la carpeta:
   ```bash
   mysql -u <usuario> -p <base_de_datos> < datos_con_buscador.sql
   ```
   El volcado está limpio de datos personales, así que los usuarios tienen correos de ejemplo (`admin@example.com` y `editor@example.com`) y no tienen contraseña. Para poder entrar, genera una y guárdala en la base de datos:
   ```bash
   php -r "echo password_hash('tu_contraseña', PASSWORD_DEFAULT), PHP_EOL;"
   mysql -u <usuario> -p <base_de_datos> -e "UPDATE user SET password_hash='<hash generado>' WHERE id=1;"
   ```
4. Dale a Apache permisos de escritura en `files/`:
   ```bash
   sudo chown -R www-data:www-data files/
   ```
5. Abre http://localhost/P3 en el navegador.

La guía de `P3/` todavía habla del repositorio `Quartenion/P3`, pero ese proyecto ahora está en esta carpeta.

## Estructura

```
ACTIVIDADES/   <- ejercicio de clase con XML y DTD
P#1/           <- catálogo de videojuegos en XML
P#2/, P2/      <- paquetes de Omeka
P3/            <- repositorio de astronomía con Omeka S
├── cosechador_*.py, mapas_celestes.py...   <- scripts que recogen el contenido
├── *.csv                                   <- datos listos para importar
├── datos_con_buscador.sql                  <- volcado de la base de datos, sin datos personales
└── modules/                                <- módulos de Omeka S
```
