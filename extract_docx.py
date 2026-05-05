import zipfile
import os

docx_path = r'C:\Users\zians\Downloads\SEAI - II\DOCS - ALL\Smart_Attendance_Research_Paper.docx'
extract_dir = r'C:\Users\zians\Downloads\SEAI - II\DOCS - ALL\temp_docx'

with zipfile.ZipFile(docx_path, 'r') as zip_ref:
    zip_ref.extractall(extract_dir)

print("Extracted to", extract_dir)
