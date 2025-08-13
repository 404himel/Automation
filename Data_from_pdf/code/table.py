import tabula
#if the table in the pdf in text form 
file_path = '/home/himel/Documents/Data_from_pdf/books/1-s2.0-S2949719124000177-main.pdf'

tables = tabula.read_pdf(file_path, pages='all', lattice=True)
print(tables)
