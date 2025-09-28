
import io

from zipfile import ZipFile
from pypdf import PdfReader



def test_pdf(create_zip):
    with ZipFile(create_zip) as z:
        pdf_txt = z.read("test_pdf.pdf")
    read = PdfReader(io.BytesIO(pdf_txt))
    text = "".join(page.extract_text() or "" for page in read.pages)
    assert "Это документ в формате PDF, который был создан для тестирования загрузки файлов." in text




def test_csv(create_zip):
    with ZipFile(create_zip) as z:
        csv_bytes = z.read("test_csv.csv")
        csv_text = csv_bytes.decode('utf-8')

        # Просто проверяем, что нужный текст есть в файле
        assert "1,DD37Cf93aecA6Dc,Sheryl,Baxter,Rasmussen Group" in csv_text


#1,DD37Cf93aecA6Dc,Sheryl,Baxter,Rasmussen Group,East Leonard,Chile,229.077.5154,397.884.0519x718,zunigavanessa@smith.info,2020-08-24,http://www.stephenson.com/

