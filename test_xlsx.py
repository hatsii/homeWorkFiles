
import io
from zipfile import ZipFile
import pandas as pd




def test_xlsx(create_zip):
    with ZipFile(create_zip) as zf:
        with zf.open("test_xlsx.xlsx") as file_xlsx:  # добавил .xlsx
            read_xlsx = pd.read_excel(io.BytesIO(file_xlsx.read()))
            # Проверяем, что email есть в любой ячейке таблицы
            assert (read_xlsx == 'iivanova@company.ru').any().any()

