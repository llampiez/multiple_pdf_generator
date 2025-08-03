# Multiple PDF Generator

This project generates PDF files from images based on information contained in a data file. It also generates a JSON index file with metadata for each created PDF.

## Project Structure

```
multiple_pdf_generator/
├── data.txt              # File with image data
├── image-files/          # Folder with JPG images
├── pdf-files/           # Folder where PDFs are generated
├── index.json           # Index file with metadata (generated)
├── pdf_generator.py     # Main script
├── requirements.txt     # Python dependencies
└── README.md           # This file
```

## Installation

1. Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

1. Make sure the `data.txt` file is in the root directory
2. Place images in the `image-files/` folder
3. Run the script:

```bash
python pdf_generator.py
```

## Input Data

### `data.txt` File

The file must have the following CSV format:

```csv
img_name,date,number,type
image_001,1948-11-01T00:00:00.000Z,22758,ordinary
image_002,NULL,NULL,NULL
image_003,NULL,NULL,NULL
image_004,1948-11-02T00:00:00.000Z,22759,ordinary
image_005,NULL,NULL,NULL
image_006,NULL,NULL,NULL
```

#### `data.txt` File Columns:

- **img_name**: Image name (any naming convention is valid)
- **date**: Date in ISO format (e.g., 1948-11-01T00:00:00.000Z)
- **number**: Gazette number (e.g., 22758)
- **type**: Document type (e.g., ordinary, extraordinary)

**Important Notes:**

- Only rows with valid data (not NULL) will generate PDFs
- Images with NULL data belong to the previous valid group
- Any image naming convention is supported
- The order in data.txt determines the order in PDFs

### `image-files/` Folder

Must contain JPG images with the exact names specified in `data.txt`:

```
image-files/
├── image_001.jpg
├── image_002.jpg
├── image_003.jpg
├── image_004.jpg
├── image_005.jpg
├── image_006.jpg
└── [any_image_name].jpg
```

**Image Requirements:**

- Format: JPG
- Naming: Any convention (must match data.txt exactly)
- Quality: High resolution recommended
- Proportion: Any proportion (system adapts automatically)

## Output Data

### PDF Files (`pdf-files/`)

PDFs are generated with unique names using UUIDs:

```
pdf-files/
├── a1b2c3d4-e5f6-7890-abcd-ef1234567890.pdf
├── b2c3d4e5-f6g7-8901-bcde-f23456789012.pdf
└── [uuid].pdf
```

**PDF Characteristics:**

- Each image occupies a full page
- Images are adjusted to 100% of page width or height
- No white borders around images
- A4 format
- Maintains original image proportions
- Images appear in the exact order from data.txt

### `index.json` File

Generated in the root directory with metadata from all PDFs:

```json
[
  {
    "uuid": "12345678-9abc-def0-1234-567890abcdef",
    "jurisdiction": "Venezuela",
    "type": "ordinary",
    "publicationDate": "1948-11-01T00:00:00.000Z",
    "gazetteNumber": 22758,
    "fileUrl": "https://venley.blob.core.windows.net/gazettes/a1b2c3d4-e5f6-7890-abcd-ef1234567890.pdf",
    "createdAt": "2025-08-03T21:19:49.959714Z",
    "updatedAt": "2025-08-03T21:19:49.959714Z"
  },
  {
    "uuid": "87654321-cba9-0fed-4321-fedcba098765",
    "jurisdiction": "Venezuela",
    "type": "ordinary",
    "publicationDate": "1948-11-02T00:00:00.000Z",
    "gazetteNumber": 22759,
    "fileUrl": "https://venley.blob.core.windows.net/gazettes/b2c3d4e5-f6g7-8901-bcde-f23456789012.pdf",
    "createdAt": "2025-08-03T21:19:49.959714Z",
    "updatedAt": "2025-08-03T21:19:49.959714Z"
  }
]
```

#### `index.json` Fields:

- **uuid**: Unique object identifier
- **jurisdiction**: Always "Venezuela"
- **type**: Document type (ordinary/extraordinary)
- **publicationDate**: Publication date in ISO format
- **gazetteNumber**: Gazette number
- **fileUrl**: PDF URL with unique UUID
- **createdAt**: Record creation date
- **updatedAt**: Last update date

## How It Works

1. **Data Reading**: The script reads `data.txt` and groups images by valid data rows
2. **Image Processing**: For each group, it uses images in the exact order from data.txt
3. **PDF Generation**: Creates PDFs with unique UUIDs, each image on a page
4. **Index Creation**: Generates `index.json` with metadata from all PDFs

## Grouping Logic

The system groups images based on data.txt structure:

```
img_name,date,number,type
image_001,1948-11-01T00:00:00.000Z,22758,ordinary  ← Starts PDF 1
image_002,NULL,NULL,NULL                              ← Belongs to PDF 1
image_003,NULL,NULL,NULL                              ← Belongs to PDF 1
image_004,1948-11-02T00:00:00.000Z,22759,ordinary  ← Starts PDF 2
image_005,NULL,NULL,NULL                              ← Belongs to PDF 2
image_006,NULL,NULL,NULL                              ← Belongs to PDF 2
```

**Result:**

- **PDF 1**: image_001.jpg, image_002.jpg, image_003.jpg
- **PDF 2**: image_004.jpg, image_005.jpg, image_006.jpg

## Technical Features

- **Scalable**: Can process hundreds of thousands of rows in `data.txt`
- **Flexible Naming**: Supports any image naming convention
- **Unique UUIDs**: Each PDF and JSON object has unique identifiers
- **No Distortion**: Images maintain their original proportions
- **Maximum Usage**: Images occupy 100% of the page
- **Standard Format**: ISO dates, structured JSON
- **Order Preservation**: Maintains exact order from data.txt

## Dependencies

- **Pillow**: Image processing
- **reportlab**: PDF generation
- **uuid**: Unique identifier generation

## Complete Usage Example

1. Prepare `data.txt` with image data (any naming convention)
2. Place images in `image-files/` with matching names
3. Run `python pdf_generator.py`
4. Get PDFs in `pdf-files/` and `index.json` in root directory
