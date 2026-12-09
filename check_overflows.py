import pptx
import sys
sys.stdout.reconfigure(encoding='utf-8')

prs = pptx.Presentation('Review_3_Presentation_Final.pptx')
slide_h = prs.slide_height / 914400
slide_w = prs.slide_width / 914400
print(f'Slide dimensions: {slide_w:.2f} x {slide_h:.2f} inches\n')

expected_titles = [
    "Title Slide",
    "Approval Mail From Guide",
    "Aim",
    "Abstract",
    "Literature Review",
    "Research Gap",
    "Objectives",
    "Framework/Architecture/Block Diagram",
    "Functional Requirements",
    "Modules",
    "Experiments and Results",
    "Conclusion and Future Work",
    "Outcome Achieved",
    "References"
]

total_issues = 0

for idx, s in enumerate(prs.slides):
    print(f'=== SLIDE {idx+1}: Expected Title -> \"{expected_titles[idx]}\" ===')
    slide_issues = 0
    for shp in s.shapes:
        top = shp.top / 914400
        left = shp.left / 914400
        w = shp.width / 914400
        h = shp.height / 914400
        bottom = top + h
        right = left + w
        
        # Safe bounds: content must not go below 6.85 inches (footers are at 6.95)
        is_overflow = (bottom > 6.85 and "Placeholder" not in shp.name) or (right > 13.20 and "Placeholder" not in shp.name)
        
        if shp.has_text_frame:
            txt = shp.text_frame.text.strip().replace('\n', ' ')
            flag = "⚠️ **OVERFLOW**" if is_overflow else "✓"
            if is_overflow:
                slide_issues += 1
                total_issues += 1
            print(f'  [{flag}] Text \"{shp.name}\": bounds=({left:.2f}, {top:.2f}, {w:.2f}, {h:.2f}), bot={bottom:.2f}')
            if len(txt) > 0:
                print(f'       content: {txt[:75]}...')
        elif shp.shape_type == pptx.enum.shapes.MSO_SHAPE_TYPE.PICTURE:
            flag = "⚠️ **PICTURE OVERFLOW**" if is_overflow else "✓"
            if is_overflow:
                slide_issues += 1
                total_issues += 1
            print(f'  [{flag}] PICTURE \"{shp.name}\": bounds=({left:.2f}, {top:.2f}, {w:.2f}, {h:.2f}), bot={bottom:.2f}')
        elif shp.has_table:
            flag = "⚠️ **TABLE OVERFLOW**" if is_overflow else "✓"
            if is_overflow:
                slide_issues += 1
                total_issues += 1
            print(f'  [{flag}] TABLE \"{shp.name}\": bounds=({left:.2f}, {top:.2f}, {w:.2f}, {h:.2f}), bot={bottom:.2f}')

    if slide_issues == 0:
        print(f'  ==> Slide {idx+1} STATUS: PERFECT (Zero Overflows)\n')
    else:
        print(f'  ==> Slide {idx+1} STATUS: {slide_issues} WARNINGS\n')

print(f'\nTotal Layout Issues Found: {total_issues}')
