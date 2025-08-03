import csv
import os
import uuid
import json
from datetime import datetime
from PIL import Image
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.utils import ImageReader
import io

def read_data_file(filename):
    """Reads data.txt file and returns processed data"""
    pdf_groups = {}
    current_group = None
    
    with open(filename, 'r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        
        for row in reader:
            img_name = row['img_name']
            date = row['date']
            number = row['number']
            type_val = row['type']
            
            # If row has valid data (not NULL), start a new group
            if date != 'NULL' and number != 'NULL' and type_val != 'NULL':
                # Create unique key for PDF
                pdf_key = f"{date}_{number}_{type_val[0]}"  # type_val[0] takes the first letter of the type
                
                if pdf_key not in pdf_groups:
                    pdf_groups[pdf_key] = {
                        'date': date,
                        'number': number,
                        'type': type_val,
                        'images': []
                    }
                
                current_group = pdf_key
                # Add image to the current group
                pdf_groups[current_group]['images'].append(img_name)
            
            # If row has NULL data, add image to current group (if exists)
            elif current_group is not None:
                pdf_groups[current_group]['images'].append(img_name)
    
    return pdf_groups



def create_pdf(pdf_info, output_dir):
    """Creates a PDF with the specified images"""
    date = pdf_info['date']
    number = pdf_info['number']
    type_val = pdf_info['type']
    
    # Use the UUID that was already generated
    pdf_uuid = pdf_info['pdf_uuid']
    
    # Create PDF filename with UUID
    pdf_filename = f"{pdf_uuid}.pdf"
    pdf_path = os.path.join(output_dir, pdf_filename)
    
    # Show processing message with PDF filename
    print(f"Processing: {pdf_filename}")
    
    # Use images directly from data.txt
    all_images = pdf_info['images']  # Use images in the order they appear in data.txt
    
    # Create PDF
    c = canvas.Canvas(pdf_path, pagesize=A4)
    page_width, page_height = A4
    
    for i, img_name in enumerate(all_images):
        img_path = os.path.join('image-files', f"{img_name}.jpg")
        
        if os.path.exists(img_path):
            # Open image
            img = Image.open(img_path)
            
            # Calculate dimensions to fit the full page
            img_width, img_height = img.size
            aspect_ratio = img_width / img_height
            
            # Adjust image to occupy the entire page without borders
            if aspect_ratio > 1:  # Horizontal image
                # Image is wider than tall, adjust to page width
                display_width = page_width
                display_height = page_width / aspect_ratio
                x = 0
                y = (page_height - display_height) / 2
            else:  # Vertical image
                # Image is taller than wide, adjust to page height
                display_height = page_height
                display_width = page_height * aspect_ratio
                x = (page_width - display_width) / 2
                y = 0
            
            # Draw image
            c.drawImage(img_path, x, y, width=display_width, height=display_height)
            
            # Add new page if not the last image
            if i < len(all_images) - 1:
                c.showPage()
    
    c.save()
    print(f"PDF created: {pdf_path}")
    
    return pdf_info

def generate_index_json(pdf_groups):
    """Generates index.json file with information from all PDFs"""
    index_data = []
    current_time = datetime.utcnow().isoformat() + "Z"
    
    for pdf_key, pdf_info in pdf_groups.items():
        # Generate unique UUID for object
        object_uuid = str(uuid.uuid4())
        
        # Create object for index.json
        index_object = {
            "uuid": object_uuid,
            "jurisdiction": "Venezuela",
            "type": pdf_info['type'],
            "publicationDate": pdf_info['date'],  # Already in ISO format
            "gazetteNumber": int(pdf_info['number']),
            "fileUrl": f"https://venley.blob.core.windows.net/gazettes/{pdf_info['pdf_uuid']}.pdf",
            "createdAt": current_time,
            "updatedAt": current_time
        }
        
        index_data.append(index_object)
    
    # Save index.json in root directory
    index_path = 'index.json'
    with open(index_path, 'w', encoding='utf-8') as f:
        json.dump(index_data, f, indent=2, ensure_ascii=False)
    
    print(f"index.json file created: {index_path}")

def main():
    """Main function"""
    data_file = 'data.txt'
    output_dir = 'pdf-files'
    
    # Check if data file exists
    if not os.path.exists(data_file):
        print(f"Error: Data file {data_file} not found")
        return
    
    # Check if images folder exists
    if not os.path.exists('image-files'):
        print("Error: 'image-files' folder not found")
        return
    
    # Create output folder if it doesn't exist
    os.makedirs(output_dir, exist_ok=True)
    
    # Read and process data
    print("Reading data file...")
    pdf_groups = read_data_file(data_file)
    
    if not pdf_groups:
        print("No valid data found to process")
        return
    
    # Create PDFs
    print("Generating PDFs...")
    for pdf_key, pdf_info in pdf_groups.items():
        # Generate UUID for this PDF
        pdf_uuid = str(uuid.uuid4())
        pdf_filename = f"{pdf_uuid}.pdf"
        
        # Add UUID to pdf_info before creating PDF
        pdf_info['pdf_uuid'] = pdf_uuid
        updated_pdf_info = create_pdf(pdf_info, output_dir)
        pdf_groups[pdf_key] = updated_pdf_info
    
    # Generate index.json
    print("Generating index.json...")
    generate_index_json(pdf_groups)
    
    print("Process completed!")

if __name__ == "__main__":
    main() 