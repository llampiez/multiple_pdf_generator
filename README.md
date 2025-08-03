# Generador de PDFs Múltiples

Este proyecto genera archivos PDF a partir de imágenes basándose en la información contenida en un archivo de datos.

## Estructura del Proyecto

```
multiple_pdf_generator/
├── data.txt              # Archivo con los datos de las imágenes
├── images/               # Carpeta con las imágenes JPG
├── pdf-files/           # Carpeta donde se generan los PDFs
├── pdf_generator.py     # Script principal
├── requirements.txt     # Dependencias de Python
└── README.md           # Este archivo
```

## Instalación

1. Instalar las dependencias:

```bash
pip install -r requirements.txt
```

## Uso

1. Asegúrate de que el archivo `data.txt` esté en el directorio raíz
2. Coloca las imágenes en la carpeta `images/`
3. Ejecuta el script:

```bash
python pdf_generator.py
```

## Formato del Archivo de Datos

El archivo `data.txt` debe tener el siguiente formato CSV:

```csv
img_name,date,number,type
IMG_0056_2,01-11-1948,22758,ordinary
IMG_0057_1,NULL,NULL,NULL
IMG_0057_2,NULL,NULL,NULL
...
```

## Cómo Funciona

1. El script lee `data.txt` y busca filas con datos válidos (no NULL)
2. Para cada grupo de datos válidos, crea un PDF con el formato: `{fecha}_{número}_{tipo[0]}.pdf`
3. Genera secuencias de imágenes a partir de la imagen inicial del grupo
4. Cada imagen se coloca en una página separada del PDF

## Ejemplo de Salida

- `01-11-1948_22758_o.pdf` (con imágenes IMG_0056_2 hasta IMG_0060_1)
- `02-11-1948_22759_e.pdf` (con imágenes IMG_0060_2 hasta IMG_0064_1)
