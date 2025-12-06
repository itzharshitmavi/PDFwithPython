import PyPDF2
import os
pdf_folder = 'C:/Users/vivsh/PycharmProjects/PDFwithPython/pdfs'
output_file = os.path.join(pdf_folder, 'super.pdf')
def pdf_combiner(pdf_folder_path):
    merger = PyPDF2.PdfMerger()
    pdf_list = [file for file in os.listdir(pdf_folder_path)
                if file.lower().endswith('.pdf') and file != 'super.pdf']
    for pdf in pdf_list:
        full_path = os.path.join(pdf_folder_path, pdf)
        # print(full_path)
        merger.append(full_path)
    merger.write(output_file)
    merger.close()
pdf_combiner(pdf_folder)

