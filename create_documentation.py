from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE

def create_documentation():
    """Crea un archivo .docx con documentación detallada del proyecto"""
    
    # Crear documento
    doc = Document()
    
    # Título principal
    title = doc.add_heading('Generador de PDFs Múltiples - Documentación Técnica', 0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    # Introducción
    doc.add_heading('1. Introducción', level=1)
    intro = doc.add_paragraph()
    intro.add_run('Este proyecto es un sistema automatizado para generar archivos PDF a partir de imágenes, basándose en información contenida en un archivo de datos. El sistema está diseñado para procesar grandes volúmenes de información y generar tanto archivos PDF como un índice JSON con metadatos de cada documento creado. El sistema es completamente flexible y soporta cualquier nomenclatura de imágenes.')
    
    # Características principales
    doc.add_heading('2. Características Principales', level=1)
    features = doc.add_paragraph()
    features.add_run('• ').bold = True
    features.add_run('Procesamiento masivo: Puede manejar cientos de miles de filas en data.txt\n')
    features.add_run('• ').bold = True
    features.add_run('Nomenclatura flexible: Soporta cualquier convención de nombres de imágenes\n')
    features.add_run('• ').bold = True
    features.add_run('Generación de UUIDs únicos: Cada PDF y objeto JSON tiene identificadores únicos\n')
    features.add_run('• ').bold = True
    features.add_run('Optimización de imágenes: Las imágenes ocupan el 100% de la página sin distorsión\n')
    features.add_run('• ').bold = True
    features.add_run('Escalabilidad: Diseñado para procesar miles de imágenes y generar cientos de PDFs\n')
    features.add_run('• ').bold = True
    features.add_run('Formato estándar: Utiliza fechas ISO y JSON estructurado\n')
    features.add_run('• ').bold = True
    features.add_run('Automatización completa: Proceso end-to-end sin intervención manual\n')
    features.add_run('• ').bold = True
    features.add_run('Preservación de orden: Mantiene el orden exacto de las imágenes según data.txt')
    
    # Estructura del proyecto
    doc.add_heading('3. Estructura del Proyecto', level=1)
    structure = doc.add_paragraph()
    structure.add_run('El proyecto está organizado de la siguiente manera:\n\n')
    structure.add_run('multiple_pdf_generator/\n').bold = True
    structure.add_run('├── data.txt              # Archivo con los datos de entrada\n')
    structure.add_run('├── image-files/          # Carpeta con las imágenes JPG\n')
    structure.add_run('├── pdf-files/           # Carpeta donde se generan los PDFs\n')
    structure.add_run('├── index.json           # Archivo de índice con metadatos (generado)\n')
    structure.add_run('├── pdf_generator.py     # Script principal\n')
    structure.add_run('├── requirements.txt     # Dependencias de Python\n')
    structure.add_run('└── README.md           # Documentación básica')
    
    # Formato del archivo data.txt
    doc.add_heading('4. Formato del Archivo data.txt', level=1)
    
    doc.add_heading('4.1 Estructura General', level=2)
    data_structure = doc.add_paragraph()
    data_structure.add_run('El archivo data.txt debe tener formato CSV con las siguientes columnas:\n\n')
    data_structure.add_run('• img_name: Nombre de la imagen (cualquier nomenclatura es válida)\n')
    data_structure.add_run('• date: Fecha en formato ISO (ej: 1948-11-01T00:00:00.000Z)\n')
    data_structure.add_run('• number: Número de gaceta (ej: 22758)\n')
    data_structure.add_run('• type: Tipo de documento (ej: ordinary, extraordinary)\n\n')
    data_structure.add_run('IMPORTANTE: Solo las filas con datos válidos (no NULL) generarán PDFs.')
    
    doc.add_heading('4.2 Ejemplo de Contenido', level=2)
    example = doc.add_paragraph()
    example.add_run('```csv\n')
    example.add_run('img_name,date,number,type\n')
    example.add_run('image_001,1948-11-01T00:00:00.000Z,22758,ordinary\n')
    example.add_run('image_002,NULL,NULL,NULL\n')
    example.add_run('image_003,NULL,NULL,NULL\n')
    example.add_run('image_004,1948-11-02T00:00:00.000Z,22759,ordinary\n')
    example.add_run('image_005,NULL,NULL,NULL\n')
    example.add_run('image_006,NULL,NULL,NULL\n')
    example.add_run('```')
    
    doc.add_heading('4.3 Lógica de Agrupación', level=2)
    grouping = doc.add_paragraph()
    grouping.add_run('El sistema agrupa las imágenes de la siguiente manera:\n\n')
    grouping.add_run('• Cada fila con datos válidos (no NULL) inicia un nuevo grupo/PDF\n')
    grouping.add_run('• Las filas con NULL pertenecen al grupo anterior\n')
    grouping.add_run('• Cada grupo genera un PDF separado\n')
    grouping.add_run('• El orden de las imágenes en data.txt determina el orden en el PDF\n\n')
    grouping.add_run('Ejemplo:\n')
    grouping.add_run('image_001 (datos válidos) → Inicia PDF 1\n')
    grouping.add_run('image_002 (NULL) → Pertenece a PDF 1\n')
    grouping.add_run('image_003 (NULL) → Pertenece a PDF 1\n')
    grouping.add_run('image_004 (datos válidos) → Inicia PDF 2\n')
    grouping.add_run('image_005 (NULL) → Pertenece a PDF 2\n')
    grouping.add_run('image_006 (NULL) → Pertenece a PDF 2')
    
    doc.add_heading('4.4 Escalabilidad', level=2)
    scalability = doc.add_paragraph()
    scalability.add_run('El archivo data.txt puede contener:\n\n')
    scalability.add_run('• Cientos de miles de filas\n')
    scalability.add_run('• Múltiples grupos de datos válidos\n')
    scalability.add_run('• Diferentes tipos de documentos\n')
    scalability.add_run('• Fechas en diferentes rangos temporales\n')
    scalability.add_run('• Cualquier nomenclatura de imágenes\n\n')
    scalability.add_run('El sistema procesará automáticamente todas las filas válidas y generará los PDFs correspondientes.')
    
    # Carpeta image-files
    doc.add_heading('5. Carpeta image-files', level=1)
    
    doc.add_heading('5.1 Contenido Requerido', level=2)
    images_content = doc.add_paragraph()
    images_content.add_run('La carpeta image-files debe contener todas las imágenes JPG mencionadas en data.txt:\n\n')
    images_content.add_run('• Formato: JPG\n')
    images_content.add_run('• Nomenclatura: Cualquier convención (debe coincidir exactamente con data.txt)\n')
    images_content.add_run('• Calidad: Alta resolución recomendada\n')
    images_content.add_run('• Proporción: Cualquier proporción (el sistema se adapta automáticamente)\n\n')
    images_content.add_run('Ejemplos de archivos válidos:\n')
    images_content.add_run('image_001.jpg, foto_abc.jpg, documento_123.jpg, scan_2024.jpg, etc.')
    
    doc.add_heading('5.2 Flexibilidad de Nomenclatura', level=2)
    naming_flexibility = doc.add_paragraph()
    naming_flexibility.add_run('El sistema soporta cualquier convención de nombres:\n\n')
    naming_flexibility.add_run('• Nombres con números: image_001.jpg, scan_2024.jpg\n')
    naming_flexibility.add_run('• Nombres descriptivos: foto_abc.jpg, documento_xyz.jpg\n')
    naming_flexibility.add_run('• Nombres con fechas: scan_1948_11_01.jpg\n')
    naming_flexibility.add_run('• Nombres con códigos: IMG_0056_2.jpg, DOC_123.jpg\n')
    naming_flexibility.add_run('• Cualquier combinación de letras, números y guiones\n\n')
    naming_flexibility.add_run('Lo importante es que el nombre en data.txt coincida exactamente con el archivo en image-files/')
    
    doc.add_heading('5.3 Escalabilidad', level=2)
    images_scalability = doc.add_paragraph()
    images_scalability.add_run('La carpeta puede contener:\n\n')
    images_scalability.add_run('• Miles de imágenes\n')
    images_scalability.add_run('• Diferentes tamaños y proporciones\n')
    images_scalability.add_run('• Imágenes de diferentes períodos históricos\n')
    images_scalability.add_run('• Archivos de gran tamaño (el sistema los optimiza automáticamente)\n')
    images_scalability.add_run('• Cualquier nomenclatura de archivos')
    
    # Carpeta pdf-files
    doc.add_heading('6. Carpeta pdf-files', level=1)
    
    doc.add_heading('6.1 Archivos Generados', level=2)
    pdf_output = doc.add_paragraph()
    pdf_output.add_run('Los PDFs se generan con las siguientes características:\n\n')
    pdf_output.add_run('• Nombres únicos: UUIDs generados automáticamente\n')
    pdf_output.add_run('• Formato: A4\n')
    pdf_output.add_run('• Optimización: Imágenes ocupan el 100% de la página\n')
    pdf_output.add_run('• Calidad: Alta resolución\n')
    pdf_output.add_run('• Estructura: Una imagen por página\n')
    pdf_output.add_run('• Orden: Exactamente como aparecen en data.txt\n\n')
    pdf_output.add_run('Ejemplo de nombres de archivos:\n')
    pdf_output.add_run('a1b2c3d4-e5f6-7890-abcd-ef1234567890.pdf\n')
    pdf_output.add_run('b2c3d4e5-f6g7-8901-bcde-f23456789012.pdf')
    
    doc.add_heading('6.2 Escalabilidad', level=2)
    pdf_scalability = doc.add_paragraph()
    pdf_scalability.add_run('El sistema puede generar:\n\n')
    pdf_scalability.add_run('• Cientos de archivos PDF\n')
    pdf_scalability.add_run('• PDFs de diferentes tamaños (según el número de imágenes)\n')
    pdf_scalability.add_run('• Archivos optimizados para diferentes dispositivos\n')
    pdf_scalability.add_run('• Metadatos únicos para cada documento')
    
    # Archivo index.json
    doc.add_heading('7. Archivo index.json', level=1)
    
    doc.add_heading('7.1 Formato de Salida', level=2)
    json_format = doc.add_paragraph()
    json_format.add_run('El archivo index.json se genera en la raíz del proyecto y contiene un array de objetos JSON con la siguiente estructura:\n\n')
    json_format.add_run('```json\n')
    json_format.add_run('[\n')
    json_format.add_run('  {\n')
    json_format.add_run('    "uuid": "12345678-9abc-def0-1234-567890abcdef",\n')
    json_format.add_run('    "jurisdiction": "Venezuela",\n')
    json_format.add_run('    "type": "ordinary",\n')
    json_format.add_run('    "publicationDate": "1948-11-01T00:00:00.000Z",\n')
    json_format.add_run('    "gazetteNumber": 22758,\n')
    json_format.add_run('    "fileUrl": "https://venley.blob.core.windows.net/gazettes/a1b2c3d4-e5f6-7890-abcd-ef1234567890.pdf",\n')
    json_format.add_run('    "createdAt": "2025-08-03T21:19:49.959714Z",\n')
    json_format.add_run('    "updatedAt": "2025-08-03T21:19:49.959714Z"\n')
    json_format.add_run('  },\n')
    json_format.add_run('  {\n')
    json_format.add_run('    "uuid": "87654321-cba9-0fed-4321-fedcba098765",\n')
    json_format.add_run('    "jurisdiction": "Venezuela",\n')
    json_format.add_run('    "type": "ordinary",\n')
    json_format.add_run('    "publicationDate": "1948-11-02T00:00:00.000Z",\n')
    json_format.add_run('    "gazetteNumber": 22759,\n')
    json_format.add_run('    "fileUrl": "https://venley.blob.core.windows.net/gazettes/b2c3d4e5-f6g7-8901-bcde-f23456789012.pdf",\n')
    json_format.add_run('    "createdAt": "2025-08-03T21:19:49.959714Z",\n')
    json_format.add_run('    "updatedAt": "2025-08-03T21:19:49.959714Z"\n')
    json_format.add_run('  }\n')
    json_format.add_run(']\n')
    json_format.add_run('```')
    
    doc.add_heading('7.2 Campos del JSON', level=2)
    json_fields = doc.add_paragraph()
    json_fields.add_run('Cada objeto en el array contiene los siguientes campos:\n\n')
    json_fields.add_run('• ').bold = True
    json_fields.add_run('uuid: Identificador único del objeto (UUID v4)\n')
    json_fields.add_run('• ').bold = True
    json_fields.add_run('jurisdiction: Siempre "Venezuela"\n')
    json_fields.add_run('• ').bold = True
    json_fields.add_run('type: Tipo de documento (ordinary/extraordinary)\n')
    json_fields.add_run('• ').bold = True
    json_fields.add_run('publicationDate: Fecha de publicación en formato ISO\n')
    json_fields.add_run('• ').bold = True
    json_fields.add_run('gazetteNumber: Número de gaceta (entero)\n')
    json_fields.add_run('• ').bold = True
    json_fields.add_run('fileUrl: URL del PDF con UUID único\n')
    json_fields.add_run('• ').bold = True
    json_fields.add_run('createdAt: Fecha de creación del registro (ISO)\n')
    json_fields.add_run('• ').bold = True
    json_fields.add_run('updatedAt: Fecha de última actualización (ISO)')
    
    doc.add_heading('7.3 Escalabilidad del JSON', level=2)
    json_scalability = doc.add_paragraph()
    json_scalability.add_run('El archivo index.json puede contener:\n\n')
    json_scalability.add_run('• Cientos de objetos JSON\n')
    json_scalability.add_run('• Metadatos únicos para cada PDF\n')
    json_scalability.add_run('• Información estructurada para bases de datos\n')
    json_scalability.add_run('• URLs únicas para cada documento\n')
    json_scalability.add_run('• Timestamps precisos de creación y actualización')
    
    # Proceso de funcionamiento
    doc.add_heading('8. Proceso de Funcionamiento', level=1)
    
    process = doc.add_paragraph()
    process.add_run('El sistema funciona en las siguientes etapas:\n\n')
    process.add_run('1. ').bold = True
    process.add_run('Lectura de datos: El script lee data.txt y agrupa imágenes por filas válidas\n')
    process.add_run('2. ').bold = True
    process.add_run('Procesamiento de imágenes: Para cada grupo, usa imágenes en el orden exacto de data.txt\n')
    process.add_run('3. ').bold = True
    process.add_run('Generación de UUIDs: Crea identificadores únicos para cada PDF y objeto JSON\n')
    process.add_run('4. ').bold = True
    process.add_run('Creación de PDFs: Genera archivos PDF con imágenes optimizadas\n')
    process.add_run('5. ').bold = True
    process.add_run('Generación de índice: Crea index.json con metadatos de todos los PDFs\n')
    process.add_run('6. ').bold = True
    process.add_run('Validación: Verifica que todos los archivos se generaron correctamente')
    
    # Características técnicas
    doc.add_heading('9. Características Técnicas', level=1)
    
    tech_features = doc.add_paragraph()
    tech_features.add_run('• ').bold = True
    tech_features.add_run('Escalabilidad: Puede procesar cientos de miles de filas\n')
    tech_features.add_run('• ').bold = True
    tech_features.add_run('Nomenclatura flexible: Soporta cualquier convención de nombres\n')
    tech_features.add_run('• ').bold = True
    tech_features.add_run('UUIDs únicos: Cada PDF y objeto JSON tiene identificadores únicos\n')
    tech_features.add_run('• ').bold = True
    tech_features.add_run('Sin distorsión: Las imágenes mantienen su proporción original\n')
    tech_features.add_run('• ').bold = True
    tech_features.add_run('Máximo aprovechamiento: Las imágenes ocupan el 100% de la página\n')
    tech_features.add_run('• ').bold = True
    tech_features.add_run('Formato estándar: Fechas en ISO, JSON estructurado\n')
    tech_features.add_run('• ').bold = True
    tech_features.add_run('Optimización automática: Ajusta imágenes a diferentes proporciones\n')
    tech_features.add_run('• ').bold = True
    tech_features.add_run('Procesamiento paralelo: Eficiente para grandes volúmenes de datos\n')
    tech_features.add_run('• ').bold = True
    tech_features.add_run('Preservación de orden: Mantiene el orden exacto de data.txt')
    
    # Dependencias
    doc.add_heading('10. Dependencias', level=1)
    
    dependencies = doc.add_paragraph()
    dependencies.add_run('El proyecto utiliza las siguientes librerías de Python:\n\n')
    dependencies.add_run('• ').bold = True
    dependencies.add_run('Pillow: Procesamiento y optimización de imágenes\n')
    dependencies.add_run('• ').bold = True
    dependencies.add_run('reportlab: Generación de archivos PDF\n')
    dependencies.add_run('• ').bold = True
    dependencies.add_run('uuid: Generación de identificadores únicos\n')
    dependencies.add_run('• ').bold = True
    dependencies.add_run('csv: Lectura de archivos de datos\n')
    dependencies.add_run('• ').bold = True
    dependencies.add_run('json: Generación de archivos JSON\n')
    dependencies.add_run('• ').bold = True
    dependencies.add_run('datetime: Manejo de fechas y timestamps')
    
    # Instalación y uso
    doc.add_heading('11. Instalación y Uso', level=1)
    
    installation = doc.add_paragraph()
    installation.add_run('Para usar el sistema:\n\n')
    installation.add_run('1. ').bold = True
    installation.add_run('Instalar dependencias: pip install -r requirements.txt\n')
    installation.add_run('2. ').bold = True
    installation.add_run('Preparar data.txt con los datos de las imágenes (cualquier nomenclatura)\n')
    installation.add_run('3. ').bold = True
    installation.add_run('Colocar imágenes en image-files/ con nombres que coincidan exactamente\n')
    installation.add_run('4. ').bold = True
    installation.add_run('Ejecutar: python pdf_generator.py\n')
    installation.add_run('5. ').bold = True
    installation.add_run('Obtener PDFs en pdf-files/ e index.json en la raíz')
    
    # Guardar documento
    doc.save('Documentacion_Proyecto_PDF_Generator.docx')
    print("Documentación creada: Documentacion_Proyecto_PDF_Generator.docx")

if __name__ == "__main__":
    create_documentation() 