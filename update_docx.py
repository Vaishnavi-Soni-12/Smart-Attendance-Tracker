import shutil
import os
import zipfile

new_arch_img = r'C:\Users\zians\Downloads\SEAI - II\DOCS - ALL\architecture.png'
target_img = r'C:\Users\zians\Downloads\SEAI - II\DOCS - ALL\temp_docx\word\media\image5.png'

# Copy the new architecture image over image5.png
shutil.copy(new_arch_img, target_img)

# Zip the temp_docx directory back into the docx file
extract_dir = r'C:\Users\zians\Downloads\SEAI - II\DOCS - ALL\temp_docx'
docx_path = r'C:\Users\zians\Downloads\SEAI - II\DOCS - ALL\Smart_Attendance_Research_Paper.docx'

with zipfile.ZipFile(docx_path, 'w', zipfile.ZIP_DEFLATED) as zip_ref:
    for root, dirs, files in os.walk(extract_dir):
        for file in files:
            file_path = os.path.join(root, file)
            # The archive name should be relative to the extract_dir
            arcname = os.path.relpath(file_path, extract_dir)
            zip_ref.write(file_path, arcname)

print("Updated the docx successfully!")
