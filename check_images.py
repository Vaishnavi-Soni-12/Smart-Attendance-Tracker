import cv2
import os

media_dir = r'C:\Users\zians\Downloads\SEAI - II\DOCS - ALL\temp_docx\word\media'
for i in range(2, 6):
    img_path = os.path.join(media_dir, f'image{i}.png')
    if os.path.exists(img_path):
        img = cv2.imread(img_path)
        if img is not None:
            print(f'image{i}.png: shape={img.shape}')
