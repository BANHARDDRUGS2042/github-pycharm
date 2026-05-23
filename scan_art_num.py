from pypdf import PdfReader #import pdf method

reader = PdfReader(r"C:\Users\elias\PycharmProjects\github-pycharm\SS26 OS Module Vollpreis.pdf") #create reader object

inp_raw = input("Type number: ")
inp = inp_raw[7 : 12]

b = range(len(reader.pages))
full_text = ""
for i in b:
    page = reader.pages[i]      # creating a page object on reader object
    page_text = (page.extract_text())  #extract text from page
    full_text = full_text + page_text  #get full text

if inp in full_text: #find string in full text
    pos1 = full_text.find(inp)
    pos2 = full_text.index("/", pos1)
    outp = (full_text[pos2-4 : pos2+2])

    print(outp)