import PyPDF2
with open('pdfs/zummy.pdf', 'rb') as file:  #rb=read binary
    # print(file)
    reader = PyPDF2.PdfReader(file)
    # print(len(reader.pages))
    # print(reader.pages[0])
    page = reader.pages[0]
    page.rotate(90)
    writer = PyPDF2.PdfWriter()
    writer.add_page(page)
    with open('pdfs/tilt.pdf', 'wb') as new_file:
        writer.write(new_file)

