# Tutorial de Configuración - Proyecto Omeka S con IIIF

## 📋 Tabla de Contenidos
1. [Requisitos Previos](#requisitos-previos)
2. [Instalación Inicial](#instalación-inicial)
3. [Configuración del Entorno](#configuración-del-entorno)
4. [Configuración de la Base de Datos](#configuración-de-la-base-de-datos)
5. [Configuración de PHP](#configuración-de-php)
6. [Permisos de Archivos](#permisos-de-archivos)
7. [Activación de Módulos](#activación-de-módulos)
8. [Verificación del Sistema](#verificación-del-sistema)
9. [Solución de Problemas Comunes](#solución-de-problemas-comunes)

---

## 🔧 Requisitos Previos

Antes de comenzar, asegúrate de tener instalado:

- **WSL2** (Windows Subsystem for Linux) con Ubuntu
- **PHP 7.4 o superior** (recomendado PHP 8.1)
- **MySQL/MariaDB**
- **Apache2** o **Nginx**
- **Git**
- **Composer**
- **ImageMagick** (para procesamiento de imágenes IIIF)

---

## 📥 Instalación Inicial

### 1. Clonar el Repositorio

Abre tu terminal de WSL y ejecuta:

```bash
# Navega a tu directorio home
cd ~

# Clona el repositorio
git clone https://github.com/Quartenion/P3.git

# Entra al directorio del proyecto
cd P3
```

### 2. Verificar la Estructura del Proyecto

Deberías ver la siguiente estructura:

```
P3/
├── application/
├── config/
├── modules/
│   ├── Common/
│   ├── CSVImport/
│   ├── IiifServer/
│   ├── MetadataBrowse/
│   └── UniversalViewer/
├── files/
├── logs/
└── vendor/
```

---

## ⚙️ Configuración del Entorno

### 1. Instalar Dependencias de PHP

```bash
# Actualizar repositorios
sudo apt update

# Instalar PHP y extensiones necesarias
sudo apt install php php-cli php-mysql php-xml php-mbstring php-curl php-gd php-zip php-intl

# Instalar ImageMagick
sudo apt install imagemagick php-imagick

# Verificar instalación de ImageMagick
convert --version
```

### 2. Instalar Composer (si no está instalado)

```bash
# Descargar Composer
curl -sS https://getcomposer.org/installer | php

# Mover a directorio global
sudo mv composer.phar /usr/local/bin/composer

# Verificar instalación
composer --version
```

### 3. Instalar Dependencias del Proyecto

```bash
# Desde el directorio del proyecto
cd ~/P3

# Instalar dependencias con Composer
composer install
```

---

## 🗄️ Configuración de la Base de Datos

### 1. Crear la Base de Datos

```bash
# Acceder a MySQL
sudo mysql -u root -p

# Dentro de MySQL, ejecutar:
```

```sql
CREATE DATABASE omeka_p3 CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER 'omeka_user'@'localhost' IDENTIFIED BY 'tu_contraseña_segura';
GRANT ALL PRIVILEGES ON omeka_p3.* TO 'omeka_user'@'localhost';
FLUSH PRIVILEGES;
EXIT;
```

### 2. Configurar el Archivo de Base de Datos

```bash
# Copiar el archivo de ejemplo
cp config/database.ini.example config/database.ini

# Editar el archivo (usa nano, vim o tu editor preferido)
nano config/database.ini
```

Contenido del archivo `database.ini`:

```ini
user     = "omeka_user"
password = "tu_contraseña_segura"
dbname   = "omeka_p3"
host     = "localhost"
```

> [!IMPORTANT]
> El archivo `database.ini` está en `.gitignore` por seguridad. **NUNCA** lo subas a GitHub.

---

## 🐘 Configuración de PHP

### 1. Aumentar el Límite de Memoria

El procesamiento de imágenes IIIF requiere más memoria. Edita el archivo `php.ini`:

```bash
# Encontrar la ubicación de php.ini
php --ini

# Editar el archivo (ejemplo para PHP 8.1)
sudo nano /etc/php/8.1/apache2/php.ini
```

Busca y modifica estas líneas:

```ini
memory_limit = 512M
upload_max_filesize = 64M
post_max_size = 64M
max_execution_time = 300
```

### 2. Reiniciar Apache

```bash
sudo service apache2 restart
```

---

## 📁 Permisos de Archivos

Es crucial establecer los permisos correctos para que Omeka pueda escribir archivos:

```bash
# Desde el directorio del proyecto
cd ~/P3

# Establecer permisos para directorios de escritura
sudo chown -R www-data:www-data files/
sudo chown -R www-data:www-data logs/
sudo chmod -R 775 files/
sudo chmod -R 775 logs/

# Si necesitas permisos más permisivos temporalmente (solo para desarrollo)
sudo chmod -R 777 files/
sudo chmod -R 777 logs/
```

> [!WARNING]
> Los permisos 777 son inseguros para producción. Úsalos solo en desarrollo local.

---

## 🔌 Activación de Módulos

### 1. Acceder al Panel de Administración

1. Abre tu navegador y ve a: `http://localhost/P3/admin`
2. Inicia sesión con tus credenciales de administrador

### 2. Activar Módulos en Orden

Es importante activar los módulos en este orden específico:

1. **Common** (dependencia para otros módulos)
   - Ve a: Módulos → Common → Instalar
   
2. **CSVImport** (para importar datos)
   - Ve a: Módulos → CSV Import → Instalar

3. **MetadataBrowse** (navegación de metadatos)
   - Ve a: Módulos → Metadata Browse → Instalar

4. **IiifServer** (servidor IIIF)
   - Ve a: Módulos → IIIF Server → Instalar
   - Configura las opciones según tus necesidades

5. **UniversalViewer** (visor de imágenes IIIF)
   - Ve a: Módulos → Universal Viewer → Instalar

> [!TIP]
> Si algún módulo falla al instalar, verifica los logs en `logs/application.log`

---

## ✅ Verificación del Sistema

### 1. Verificar ImageMagick

Ejecuta el script de prueba incluido:

```bash
cd ~/P3
php test_module_paths.php
```

Deberías ver información sobre los paths de los módulos.

### 2. Verificar IIIF Server

1. Sube una imagen a un item en Omeka
2. Ve a la página del item
3. Deberías ver el visor Universal Viewer mostrando la imagen
4. Verifica que la URL del manifest funcione:
   ```
   http://localhost/P3/iiif/[item-id]/manifest
   ```

### 3. Verificar Logs

```bash
# Ver los últimos errores
tail -f ~/P3/logs/application.log
```

---

## 🔍 Solución de Problemas Comunes

### Error: "Class 'Common\TraitModule' not found"

**Solución:**
```bash
# Verifica que el módulo Common esté instalado
ls -la ~/P3/modules/Common/

# Reinstala el módulo desde el panel de administración
# Módulos → Common → Desinstalar → Instalar
```

### Error: HTTP 503 al cargar tiles

**Causas posibles:**
1. **Memoria insuficiente**: Aumenta `memory_limit` en `php.ini`
2. **ImageMagick no configurado**: Verifica `config/local.config.php`
3. **Permisos incorrectos**: Revisa permisos de `files/`

**Verificar configuración:**
```bash
# Ver configuración actual
cat ~/P3/config/local.config.php | grep -A 10 "cli"
```

### Error: "Permission denied" al subir archivos

**Solución:**
```bash
# Restablecer permisos
cd ~/P3
sudo chown -R www-data:www-data files/
sudo chmod -R 775 files/
```

### El visor no muestra imágenes

**Pasos de diagnóstico:**

1. Verifica que ImageMagick esté instalado:
   ```bash
   convert --version
   ```

2. Verifica la configuración en `local.config.php`:
   ```bash
   cat config/local.config.php
   ```

3. Revisa los logs de Apache:
   ```bash
   sudo tail -f /var/log/apache2/error.log
   ```

4. Verifica que el archivo de imagen exista:
   ```bash
   ls -lh files/original/[hash].jpg
   ```

---

## 🔄 Flujo de Trabajo con Git

### Obtener Últimos Cambios

```bash
# Asegúrate de estar en la rama main
git checkout main

# Obtener cambios del repositorio
git pull origin main
```

### Crear una Nueva Rama para Trabajar

```bash
# Crear y cambiar a una nueva rama
git checkout -b feature/nombre-de-tu-funcionalidad

# Hacer tus cambios...

# Ver estado de los cambios
git status

# Añadir archivos modificados
git add .

# Hacer commit
git commit -m "Descripción clara de los cambios"

# Subir tu rama al repositorio
git push origin feature/nombre-de-tu-funcionalidad
```

### Sincronizar con los Cambios del Equipo

```bash
# Cambiar a main
git checkout main

# Obtener últimos cambios
git pull origin main

# Volver a tu rama
git checkout feature/nombre-de-tu-funcionalidad

# Fusionar cambios de main en tu rama
git merge main
```

> [!CAUTION]
> **NUNCA** subas el archivo `config/database.ini` al repositorio. Contiene credenciales sensibles.

---

## 📚 Recursos Adicionales

- [Documentación oficial de Omeka S](https://omeka.org/s/docs/user-manual/)
- [Especificación IIIF](https://iiif.io/)
- [Universal Viewer](https://universalviewer.io/)
- [ImageMagick Documentation](https://imagemagick.org/index.php)

---

## 💡 Consejos Finales

1. **Backups regulares**: Haz copias de seguridad de la base de datos regularmente
   ```bash
   mysqldump -u omeka_user -p omeka_p3 > backup_$(date +%Y%m%d).sql
   ```

2. **Mantén el código actualizado**: Sincroniza con el repositorio frecuentemente

3. **Documenta tus cambios**: Escribe commits descriptivos

4. **Prueba antes de subir**: Verifica que todo funcione antes de hacer push

5. **Comunica con el equipo**: Usa issues y pull requests en GitHub

---

## 🆘 Contacto y Soporte

Si encuentras problemas que no puedes resolver:

1. Revisa los logs: `~/P3/logs/application.log`
2. Consulta la documentación oficial
3. Contacta al equipo a través de GitHub Issues
4. Documenta el error con capturas de pantalla y logs

---

**¡Buena suerte con el proyecto! 🚀**
