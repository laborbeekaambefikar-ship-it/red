"""
Prepend a 'List of Figures' page to ATLAS_Thesis_Figures.pdf, matching the
thesis style (Times Roman, dotted leaders, right-aligned page numbers).

Output: ATLAS_Thesis_Figures_with_LOF.pdf
"""
import fitz

src = fitz.open("ATLAS_Thesis_Figures.pdf")
A4_W = src[0].rect.width
A4_H = src[0].rect.height

# (figure_number, title, source_page_1indexed)
# After we prepend ONE LOF page, every page number shifts by +1.
figures_src = [
    ("5.1",    "Overall System Architecture of the ATLAS Smart Warehouse AGV",  1),
    ("5.2",    "Hardware Architecture and Signal-Flow Diagram of the AGV",      3),
    ("5.3",    "ROS 2 Node Communication and Topic Graph",                      4),
    ("5.4",    "End-to-End Material-Handling Mission Pipeline",                 5),
    ("5.5",    "AGV Line-Following PD Motion-Control Pipeline",                 6),
    ("5.6",    "Priority-Based Order-Management Workflow",                      7),
    ("5.7",    "Twelve-State Mission Finite State Machine",                     8),
    ("5.8",    "UR3 Manipulator Pose Sequence for Pick-and-Place",              9),
    ("5.9",    "Two-Dimensional Warehouse Floor Layout",                       10),
    ("5.10.1", "Three-Dimensional Gazebo Warehouse Environment",               11),
    ("5.10.2", "Top-Down Render of the Simulated Warehouse",                   11),
    ("5.11.1", "ATLAS AGV Operating Inside the Simulated Warehouse",           12),
    ("5.11.2", "UR3 Robotic Arm with Robotiq Gripper in Simulation",           12),
    ("5.12",   "Physical ATLAS AGV Chassis (Real-World Build Prototype)",      13),
]
figures = [(n, t, p + 1) for n, t, p in figures_src]

out = fitz.open()
page = out.new_page(width=A4_W, height=A4_H)

LEFT, RIGHT, TOP = 72.0, 72.0, 72.0
TITLE_FONT = "tibo"   # Times-Bold
BODY_FONT  = "tiro"   # Times-Roman
title_size, body_size, line_h = 22, 12, 22

# --- Title centered, with rule beneath
title = "List of Figures"
title_w = fitz.get_text_length(title, fontname=TITLE_FONT, fontsize=title_size)
title_x = (A4_W - title_w) / 2
title_y = TOP + title_size
page.insert_text((title_x, title_y), title,
                 fontname=TITLE_FONT, fontsize=title_size, color=(0, 0, 0))
page.draw_line((LEFT, title_y + 6), (A4_W - RIGHT, title_y + 6),
               color=(0, 0, 0), width=0.4)

# --- Entries
right_x = A4_W - RIGHT
y = title_y + 56
LABEL_W = max(
    fitz.get_text_length(f"Figure {n}", fontname=BODY_FONT, fontsize=body_size)
    for n, _, _ in figures
) + 12
TITLE_X = LEFT + LABEL_W

for num, ftitle, pageno in figures:
    label = f"Figure {num}"
    page.insert_text((LEFT, y), label, fontname=BODY_FONT, fontsize=body_size)
    page.insert_text((TITLE_X, y), ftitle, fontname=BODY_FONT, fontsize=body_size)

    pg_str = str(pageno)
    pg_w = fitz.get_text_length(pg_str, fontname=BODY_FONT, fontsize=body_size)
    pg_x = right_x - pg_w
    page.insert_text((pg_x, y), pg_str, fontname=BODY_FONT, fontsize=body_size)

    title_w = fitz.get_text_length(ftitle, fontname=BODY_FONT, fontsize=body_size)
    leader_start = TITLE_X + title_w + 4
    leader_end = pg_x - 4
    if leader_end > leader_start:
        unit = " ."
        unit_w = fitz.get_text_length(unit, fontname=BODY_FONT, fontsize=body_size)
        n_dots = max(0, int((leader_end - leader_start) / unit_w))
        page.insert_text((leader_start, y), unit * n_dots,
                         fontname=BODY_FONT, fontsize=body_size)

    y += line_h

out.insert_pdf(src)
out.save("ATLAS_Thesis_Figures_with_LOF.pdf",
         garbage=4, deflate=True, clean=True)
print("Wrote ATLAS_Thesis_Figures_with_LOF.pdf "
      f"({len(out)} pages, was {len(src)} pages).")
