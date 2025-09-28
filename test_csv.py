
from zipfile import ZipFile


def test_csv(create_zip):
    with ZipFile(create_zip) as z:
        csv_bytes = z.read("test_csv.csv")
        csv_text = csv_bytes.decode('utf-8')

        # Просто проверяем, что нужный текст есть в файле
        assert "1,DD37Cf93aecA6Dc,Sheryl,Baxter,Rasmussen Group" in csv_text