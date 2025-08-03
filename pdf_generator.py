import csv
import os
from PIL import Image
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.utils import ImageReader
import io

def read_data_file(filename):
    """Lee el archivo data.txt y retorna los datos procesados"""
    pdf_groups = {}
    
    with open(filename, 'r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        
        for row in reader:
            img_name = row['img_name']
            date = row['date']
            number = row['number']
            type_val = row['type']
            
            # Solo procesar filas que tienen fecha, número y tipo (no NULL)
            if date != 'NULL' and number != 'NULL' and type_val != 'NULL':
                # Crear clave única para el PDF
                pdf_key = f"{date}_{number}_{type_val[0]}"  # type_val[0] toma la primera letra del tipo
                
                if pdf_key not in pdf_groups:
                    pdf_groups[pdf_key] = {
                        'date': date,
                        'number': number,
                        'type': type_val,
                        'images': []
                    }
                
                # Agregar imagen a la lista
                pdf_groups[pdf_key]['images'].append(img_name)
    
    return pdf_groups

def get_sequential_images(start_img, count):
    """Obtiene una secuencia de imágenes a partir de una imagen inicial"""
    images = []
    
    # Extraer el número base de la imagen inicial
    # Ejemplo: IMG_0056_2 -> base: 0056, suffix: 2
    base_name = start_img.split('_')[1]  # 0056
    suffix = start_img.split('_')[2]     # 2
    
    current_base = int(base_name)
    current_suffix = int(suffix)
    
    for i in range(count):
        # Generar nombre de imagen
        img_name = f"IMG_{current_base:04d}_{current_suffix}"
        
        # Verificar si la imagen existe
        img_path = os.path.join('images', f"{img_name}.jpg")
        if os.path.exists(img_path):
            images.append(img_name)
        
        # Incrementar contador
        current_suffix += 1
        if current_suffix > 2:  # Resetear a 1 y incrementar base
            current_suffix = 1
            current_base += 1
    
    return images

def create_pdf(pdf_info, output_dir):
    """Crea un PDF con las imágenes especificadas"""
    date = pdf_info['date']
    number = pdf_info['number']
    type_val = pdf_info['type']
    
    # Crear nombre del archivo PDF
    pdf_filename = f"{date}_{number}_{type_val[0]}.pdf"
    pdf_path = os.path.join(output_dir, pdf_filename)
    
    # Obtener imágenes secuenciales
    start_image = pdf_info['images'][0]  # Primera imagen del grupo
    all_images = get_sequential_images(start_image, 8)  # Obtener 8 imágenes secuenciales
    
    # Crear PDF
    c = canvas.Canvas(pdf_path, pagesize=A4)
    page_width, page_height = A4
    
    for i, img_name in enumerate(all_images):
        img_path = os.path.join('images', f"{img_name}.jpg")
        
        if os.path.exists(img_path):
            # Abrir imagen
            img = Image.open(img_path)
            
            # Calcular dimensiones para ajustar a la página
            img_width, img_height = img.size
            aspect_ratio = img_width / img_height
            
            # Ajustar imagen a la página (con margen)
            margin = 50
            max_width = page_width - 2 * margin
            max_height = page_height - 2 * margin
            
            if aspect_ratio > 1:  # Imagen horizontal
                display_width = max_width
                display_height = max_width / aspect_ratio
            else:  # Imagen vertical
                display_height = max_height
                display_width = max_height * aspect_ratio
            
            # Centrar imagen en la página
            x = (page_width - display_width) / 2
            y = (page_height - display_height) / 2
            
            # Dibujar imagen
            c.drawImage(img_path, x, y, width=display_width, height=display_height)
            
            # Agregar nueva página si no es la última imagen
            if i < len(all_images) - 1:
                c.showPage()
    
    c.save()
    print(f"PDF creado: {pdf_path}")

def main():
    """Función principal"""
    data_file = 'data.txt'
    output_dir = 'pdf-files'
    
    # Verificar que el archivo de datos existe
    if not os.path.exists(data_file):
        print(f"Error: No se encontró el archivo {data_file}")
        return
    
    # Verificar que la carpeta de imágenes existe
    if not os.path.exists('images'):
        print("Error: No se encontró la carpeta 'images'")
        return
    
    # Crear carpeta de salida si no existe
    os.makedirs(output_dir, exist_ok=True)
    
    # Leer y procesar datos
    print("Leyendo archivo de datos...")
    pdf_groups = read_data_file(data_file)
    
    if not pdf_groups:
        print("No se encontraron datos válidos para procesar")
        return
    
    # Crear PDFs
    print("Generando PDFs...")
    for pdf_key, pdf_info in pdf_groups.items():
        print(f"Procesando: {pdf_key}")
        create_pdf(pdf_info, output_dir)
    
    print("¡Proceso completado!")

if __name__ == "__main__":
    main() 