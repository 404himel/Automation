import pdfplumber
import pandas as pd
import os

pdf_path = "books/1-s2.0-S2949719124000177-main.pdf"
output_dir = "pdf_output"
os.makedirs(output_dir, exist_ok=True)

# CSV for text
text_csv_path = os.path.join(output_dir, "pdf_text.csv")
# Folder for images
images_dir = os.path.join(output_dir, "images")
os.makedirs(images_dir, exist_ok=True)
# Folder for tables
tables_dir = os.path.join(output_dir, "tables")
os.makedirs(tables_dir, exist_ok=True)

all_text = []

with pdfplumber.open(pdf_path) as pdf:
    for page_num, page in enumerate(pdf.pages, start=1):
        # Extract text
        text = page.extract_text()
        all_text.append([page_num, text])

        # Extract tables
        tables = page.extract_tables()
        for t_idx, table in enumerate(tables, start=1):
            df = pd.DataFrame(table[1:], columns=table[0])  # First row as header
            table_filename = os.path.join(tables_dir, f"page_{page_num}_table_{t_idx}.csv")
            df.to_csv(table_filename, index=False)

        # Extract images
        for img_idx, image in enumerate(page.images, start=1):
            img = page.crop((image["x0"], image["top"], image["x1"], image["bottom"])).to_image(resolution=150)
            img_filename = os.path.join(images_dir, f"page_{page_num}_image_{img_idx}.png")
            img.save(img_filename)

# Save all text to CSV
df_text = pd.DataFrame(all_text, columns=["Page", "Text"])
df_text.to_csv(text_csv_path, index=False)

print("✅ Extraction complete!")
print(f"Text saved to: {text_csv_path}")
print(f"Images saved to: {images_dir}")
print(f"Tables saved to: {tables_dir}")
