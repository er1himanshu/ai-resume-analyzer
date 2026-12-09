from pptx import Presentation

prs = Presentation('Review 3- 28-10- 2026.pptx')
print(f"Total slides in template: {len(prs.slides)}\n")

for idx, slide in enumerate(prs.slides):
    print(f"=== SLIDE {idx+1} ===")
    for s_idx, shape in enumerate(slide.shapes):
        txt = ""
        if shape.has_text_frame:
            txt = shape.text_frame.text.strip().replace('\n', ' // ')[:120]
        left = shape.left.inches if shape.left else 0
        top = shape.top.inches if shape.top else 0
        width = shape.width.inches if shape.width else 0
        height = shape.height.inches if shape.height else 0
        print(f"  Shape {s_idx}: '{shape.name}', pos=({left:.2f}, {top:.2f}, {width:.2f}, {height:.2f}), text=\"{txt}\"")
