import docx
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Pt, Inches

doc = docx.Document()

def add_heading(text, level=1):
    h = doc.add_heading(text, level=level)
    for run in h.runs:
        run.font.name = 'Times New Roman'
        run.font.color.rgb = docx.shared.RGBColor(0, 0, 0)
    return h

def add_paragraph(text, align=WD_ALIGN_PARAGRAPH.JUSTIFY):
    p = doc.add_paragraph()
    p.alignment = align
    run = p.add_run(text)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(12)
    return p

# --- REVIEW 1 ---
add_heading('Review 1: Quality of the Modules Developed', level=1)
doc.add_paragraph()

add_paragraph('The Smart Attendance System has been meticulously engineered with a focus on modularity, high performance, and real-time execution. The architecture is strictly decoupled, separating the heavy computational computer vision tasks from the user interface. The backend is constructed using FastAPI, ensuring asynchronous handling of client requests while simultaneously maintaining an uninterrupted video processing loop. This architectural decision prevents the Web UI from stalling or lagging during intense bounding-box calculations, proving the robustness of the system’s design.')

add_paragraph('The computer vision pipeline itself is highly modularized into independent engines. The Detection Module utilizes highly optimized Haar Cascades to achieve maximum frame rates on CPU-only edge hardware. To compensate for the known flickering issues inherent in lightweight cascades, a bespoke Centroid Tracking Module was developed. This module tracks the Euclidean distances of detected subjects across frames, assigning persistent IDs and significantly reducing false negative presence logs.')

add_paragraph('Furthermore, the system introduces advanced behavioral analytics through modular heuristics. The Zonal Distribution Module acts as a monocular depth estimator by evaluating bounding box areas, effectively classifying students into classroom rows without the need for stereo cameras. Simultaneously, the Temporal Engine calculates the statistical variance of centroid coordinates over a sliding window to produce a Kinetic Restlessness Score. The frontend is built utilizing Vanilla JavaScript and HTML5, styled with a modern "Clamorphism" aesthetic, guaranteeing cross-platform compatibility and instantaneous load times without relying on bloated UI frameworks. Overall, the software engineering practices employed result in an exceptionally robust, lightweight, and mathematically novel system.')

doc.add_page_break()

# --- REVIEW 2 ---
add_heading('Review 2: Containerization and Deployment', level=1)
doc.add_paragraph()

add_paragraph('To ensure that the Smart Attendance System remains platform-agnostic and highly reproducible across varied hardware environments, the deployment strategy heavily emphasizes containerization. By leveraging Docker, the entire ecosystem—comprising the FastAPI backend, the OpenCV processing engine, the SQLite database, and the Vanilla JavaScript frontend—is encapsulated into isolated, lightweight containers. This approach completely eradicates the "it works on my machine" paradigm by standardizing the underlying operating system, Python runtime, and critical system libraries required for computer vision.')

add_paragraph('The backend environment is containerized using a minimal Python base image (such as Python slim-buster), which dramatically reduces the overall container footprint. Critical dependencies, including libgl1-mesa-glx and libglib2.0-0, are explicitly defined in the Dockerfile to ensure OpenCV functions flawlessly in a headless Linux container. A requirements.txt file systematically handles the installation of FastAPI, Uvicorn, and NumPy. For the frontend, the static HTML, CSS, and JavaScript files can be seamlessly served either directly through FastAPI’s static file mounting or through a dedicated Nginx reverse-proxy container, providing a highly scalable and secure access point for end-users.')

add_paragraph('For orchestration and deployment, Docker Compose is utilized to bridge the backend services, ensuring that the API endpoints and the webcam streams communicate seamlessly over a bridged network. In an academic or school deployment scenario, this containerized stack is designed to be deployed directly onto edge computing devices—such as a local administrative PC or a Raspberry Pi cluster—rather than a centralized cloud server. This edge-deployment strategy ensures zero latency, strictly adheres to student data privacy by processing video feeds locally, and allows the system to operate efficiently even in environments with limited or intermittent internet connectivity.')

output_path = r'C:\Users\zians\Downloads\SEAI - II\DOCS - ALL\Project_Reviews.docx'
doc.save(output_path)
print(f"Successfully generated {output_path}")
