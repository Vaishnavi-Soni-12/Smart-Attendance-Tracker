import matplotlib.pyplot as plt
import matplotlib.patches as patches

fig, ax = plt.subplots(figsize=(10, 6))

# Define properties for blocks
box_props = dict(boxstyle="round,pad=0.5", fc="lightblue", ec="b", lw=2)
frontend_props = dict(boxstyle="round,pad=0.5", fc="lightgreen", ec="g", lw=2)
backend_props = dict(boxstyle="round,pad=0.5", fc="lightcoral", ec="r", lw=2)
db_props = dict(boxstyle="round4,pad=0.5", fc="lightgray", ec="gray", lw=2)
module_props = dict(boxstyle="round,pad=0.3", fc="white", ec="black", lw=1)

# Draw main boxes
# Frontend
ax.text(0.15, 0.8, "Frontend\n(Vanilla JS, HTML5,\nCSS3 Clamorphism)", ha="center", va="center", size=10, bbox=frontend_props)

# Backend
ax.text(0.5, 0.5, "FastAPI Backend", ha="center", va="center", size=12, weight='bold', bbox=backend_props)

# Modules inside/around Backend
ax.text(0.5, 0.75, "Face Detection\n(Haar Cascades / Dlib)", ha="center", va="center", size=9, bbox=module_props)
ax.text(0.75, 0.65, "Centroid Tracking\nEngine", ha="center", va="center", size=9, bbox=module_props)
ax.text(0.75, 0.35, "Behavioral Analytics\n- Zonal Distribution\n- Kinetic Restlessness", ha="center", va="center", size=9, bbox=module_props)

# Webcam
ax.text(0.15, 0.5, "Webcam Video Stream\n(OpenCV CAP_DSHOW)", ha="center", va="center", size=9, bbox=box_props)

# Database
ax.text(0.5, 0.2, "SQLite Database\n(attendance.db)", ha="center", va="center", size=10, bbox=db_props)

# Draw arrows (connections)
arrow_props = dict(arrowstyle="->", lw=1.5, color="black")

# Webcam to Backend
ax.annotate("", xy=(0.35, 0.5), xytext=(0.28, 0.5), arrowprops=arrow_props)
ax.annotate("", xy=(0.5, 0.71), xytext=(0.5, 0.55), arrowprops=arrow_props)
# Backend to Tracking
ax.annotate("", xy=(0.63, 0.65), xytext=(0.6, 0.55), arrowprops=arrow_props)
# Backend to Analytics
ax.annotate("", xy=(0.63, 0.35), xytext=(0.6, 0.45), arrowprops=arrow_props)
# Backend to DB
ax.annotate("", xy=(0.5, 0.26), xytext=(0.5, 0.45), arrowprops=arrow_props)
# Backend to Frontend (SSE / JSON)
ax.annotate("", xy=(0.15, 0.73), xytext=(0.4, 0.55), arrowprops=dict(arrowstyle="->", lw=1.5, color="green", connectionstyle="arc3,rad=-0.2"))

# Additional text
ax.text(0.25, 0.65, "JSON / SSE Data", ha="center", va="center", size=8, color="green", rotation=40)
ax.text(0.31, 0.48, "Frames", ha="center", va="center", size=8)

ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.axis('off')
plt.title("Smart Attendance System - Architecture Diagram", fontsize=14, weight='bold')

plt.tight_layout()
plt.savefig(r"C:\Users\zians\Downloads\SEAI - II\DOCS - ALL\architecture.png", dpi=300, bbox_inches='tight')
print("Architecture image generated successfully.")
