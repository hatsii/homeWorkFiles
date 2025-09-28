import pytest
from pathlib import Path
from zipfile import ZipFile

RESOURCES_DIR = Path(__file__).parent / "resources"
ZIP_PATH = RESOURCES_DIR / "build.zip"
@pytest.fixture(scope="function")
def create_zip():
    if ZIP_PATH.exists():
        ZIP_PATH.unlink()

    with ZipFile(ZIP_PATH, "w") as z:
        z.write(RESOURCES_DIR / "test_pdf.pdf", arcname= "test_pdf.pdf")
        z.write(RESOURCES_DIR / "test_xlsx.xlsx", arcname="test_xlsx.xlsx")
        z.write(RESOURCES_DIR / "test_csv.csv", arcname="test_csv.csv")

    return ZIP_PATH
