import pdfplumber
import pandas as pd
import os


file_path = '/home/himel/Documents/Data_from_pdf/books/partha_Sir_Conf.pdf'
output_dir = 'Partha_sir_output'
os.makedirs(output_dir,exist_ok=True)

table_dir = os.path.join(output_dir,"tables")
os.makedirs(table_dir,exist_ok=True)

all_text = []
with pdfplumber.open(file_path) as pdf:
    for page_num,page in enumerate(pdf.pages,start=1):

        text = page.extract_text()
        all_text.append([text])
        df = pd.DataFrame(all_text,columns=['info'])
        loc = os.path.join(table_dir,"text.csv")
        df.to_csv(loc,index=False)