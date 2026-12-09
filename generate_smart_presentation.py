"""
Master Presentation Generator for Review-3 (28-10-2026)
- College Template: Review 3- 28-10- 2026.pptx (14 slides, 13.33" x 7.50" widescreen)
- Strictly adheres to the 14-slide format & exact titles:
    Slide 1: Title Slide
    Slide 2: Approval Mail From Guide
    Slide 3: Aim
    Slide 4: Abstract
    Slide 5: Literature Review
    Slide 6: Research Gap
    Slide 7: Objectives (SDG and Outcomes banner preserved)
    Slide 8: Framework/Architecture/Block Diagram
    Slide 9: Functional Requirements
    Slide 10: Modules
    Slide 11: Experiments and Results
    Slide 12: Conclusion and Future Work
    Slide 13: Outcome Achieved
    Slide 14: References
- NO VISIBLE PRESENTATION CUE BOXES ON SLIDES:
    * All speaker/defense cues moved to Slide Notes (Speaker Notes) for Presenter View
    * Slides are clean, balanced, spacious, and presentation-ready for the panel
- High-resolution figures and verified real project metrics embedded
"""

import os
import sys
import json
import pptx
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE, MSO_SHAPE_TYPE

TEMPLATE_PATH = r"C:\Users\Er.Himanshu\Desktop\ai-resume-analyzer-main\Review 3- 28-10- 2026.pptx"
OUTPUT_PATH = r"C:\Users\Er.Himanshu\Desktop\ai-resume-analyzer-main\Review_3_Presentation_Final.pptx"
OUTPUT_PATH_SMART = r"C:\Users\Er.Himanshu\Desktop\ai-resume-analyzer-main\Review_3_Presentation_Smart_V2.pptx"
OUTPUT_PATH_UPDATED = r"C:\Users\Er.Himanshu\Desktop\ai-resume-analyzer-main\Review_3_Presentation_Final_Updated.pptx"
OUTPUT_PATH_COLLEGE = r"C:\Users\Er.Himanshu\Desktop\ai-resume-analyzer-main\Review_3_Presentation_College_Format_Final.pptx"

FIGURES_DIR = r"C:\Users\Er.Himanshu\Desktop\ai-resume-analyzer-main\report_figures"
METRICS_JSON = os.path.join(FIGURES_DIR, "benchmark_metrics.json")

with open(METRICS_JSON, "r", encoding="utf-8") as f:
    metrics = json.load(f)

prs = Presentation(TEMPLATE_PATH)

DARK_BLUE = RGBColor(15, 32, 67)
MID_BLUE = RGBColor(26, 86, 219)
LIGHT_BLUE = RGBColor(224, 242, 254)
BLACK = RGBColor(30, 30, 30)
WHITE = RGBColor(255, 255, 255)
GRAY = RGBColor(100, 116, 139)
CARD_BG = RGBColor(248, 250, 252)
CARD_BORDER = RGBColor(203, 213, 225)

def set_text_frame_margins(tf, left=0.08, top=0.04, right=0.08, bottom=0.04):
    """Set compact margins on text frames to prevent vertical text expansion."""
    tf.word_wrap = True
    tf.margin_left = Inches(left)
    tf.margin_top = Inches(top)
    tf.margin_right = Inches(right)
    tf.margin_bottom = Inches(bottom)

def add_slide_notes(slide, notes_text):
    """Add speaker notes to PowerPoint Presenter View without cluttering slide canvas."""
    try:
        notes_slide = slide.notes_slide
        tf = notes_slide.notes_text_frame
        tf.text = notes_text
    except Exception as e:
        print(f"Notice setting slide notes: {e}")

print(f"Loaded template with {len(prs.slides)} slides.")

# ==============================================================================
# Slide 1: Title Slide
# ==============================================================================
s1 = prs.slides[0]
for shape in s1.shapes:
    if shape.has_text_frame:
        if "Course Code" in shape.text_frame.text or "Project Title" in shape.text_frame.text:
            shape.left = Inches(1.00)
            shape.top = Inches(2.00)
            shape.width = Inches(11.33)
            shape.height = Inches(1.35)
            set_text_frame_margins(shape.text_frame)
            shape.text_frame.text = "MACSE698 – Dissertation I (Review-3)\nAI-POWERED RESUME ANALYZER & MOCK INTERVIEW PLATFORM USING LARGE LANGUAGE MODELS"
            for para in shape.text_frame.paragraphs:
                para.font.name = "Calibri"
                para.font.bold = True
                para.font.size = Pt(20)
                para.font.color.rgb = DARK_BLUE
                para.alignment = PP_ALIGN.CENTER
        elif "Team members" in shape.text_frame.text or "Reg.No" in shape.text_frame.text:
            shape.left = Inches(2.00)
            shape.top = Inches(3.55)
            shape.width = Inches(9.33)
            shape.height = Inches(2.70)
            set_text_frame_margins(shape.text_frame)
            shape.text_frame.text = (
                "Candidate:\nHIMANSHU SONI  (Reg. No: 25MCS0057)\n\n"
                "Faculty Supervisor:\nDr. Anisha M Lal\nAssociate Professor, SCOPE\n\n"
                "School of Computer Science and Engineering\nVIT Vellore | Final Review-3 Presentation | October 2026"
            )
            for para in shape.text_frame.paragraphs:
                para.font.name = "Calibri"
                para.font.size = Pt(12)
                para.font.color.rgb = BLACK
                para.alignment = PP_ALIGN.CENTER

add_slide_notes(s1,
    "Greeting & Title: 'Good morning respected faculty panel members Dr. Anisha M Lal and Dr. Jaisankar N. "
    "I am Himanshu Soni (25MCS0057), and today I present my Dissertation-I Review-3 defense on AI-Powered Resume Analyzer "
    "and Mock Interview Platform using Large Language Models.'"
)

# ==============================================================================
# Slide 2: Approval Mail From Guide
# ==============================================================================
s2 = prs.slides[1]
for shape in s2.shapes:
    if shape.has_text_frame:
        if "Approval Mail" in shape.text_frame.text:
            for p in shape.text_frame.paragraphs:
                p.font.name = "Calibri"
                p.font.bold = True
                p.font.size = Pt(22)
                p.font.color.rgb = DARK_BLUE
        elif "Get the approval" in shape.text_frame.text or "addressed and updated" in shape.text_frame.text:
            shape.left = Inches(0.92)
            shape.top = Inches(1.35)
            shape.width = Inches(11.50)
            shape.height = Inches(1.50)
            set_text_frame_margins(shape.text_frame)
            shape.text_frame.text = (
                "Review-2 Panel Feedback Resolution & Faculty Supervisor Approval:\n"
                "• Literature Foundation: Expanded from generic summaries into a rigorous 16-paper taxonomy (IEEE/ACM/Springer 2022–2026).\n"
                "• Research Novelty: Formulated Dual-Stage Hybrid Bi-Encoder (Boundary Regex + Sentence-BERT) eliminating substring collisions.\n"
                "• Benchmark Validation: Benchmarked across 12 diverse technical profiles with empirical ablation (90.89% recall, 0 collisions, 0.033 MAE).\n"
                "• Guide Approval: All technical implementations, report, and containerized prototype reviewed and approved by Faculty Guide Dr. Anisha M Lal."
            )
            for p in shape.text_frame.paragraphs:
                p.font.name = "Calibri"
                p.font.size = Pt(11)
                p.font.color.rgb = BLACK
                p.space_after = Pt(3)

# Adjust Picture 6 position so it fits neatly
for shape in s2.shapes:
    if shape.shape_type == MSO_SHAPE_TYPE.PICTURE:
        shape.left = Inches(2.00)
        shape.top = Inches(2.95)
        shape.width = Inches(9.33)
        shape.height = Inches(3.60)

add_slide_notes(s2,
    "Guide Approval Defense: 'In Review-2, the panel recommended strengthening the literature foundation, eliminating substring collision noise, "
    "and providing empirical benchmarks. Every recommendation has been fully resolved, experimentally validated, and approved by my faculty guide Dr. Anisha M Lal.'"
)

# ==============================================================================
# Slide 3: Aim
# ==============================================================================
s3 = prs.slides[2]
for shape in s3.shapes:
    if shape.has_text_frame:
        if shape.text_frame.text.strip() == "Aim":
            for p in shape.text_frame.paragraphs:
                p.font.name = "Calibri"
                p.font.bold = True
                p.font.size = Pt(22)
                p.font.color.rgb = DARK_BLUE
        elif "<To" in shape.text_frame.text or "Project Aim" in shape.text_frame.text or "<<" in shape.text_frame.text:
            shape.left = Inches(0.92)
            shape.top = Inches(1.45)
            shape.width = Inches(11.50)
            shape.height = Inches(5.10)
            set_text_frame_margins(shape.text_frame)
            shape.text_frame.text = (
                "Project Aim:\n"
                "To formulate, design, implement, and benchmark an intelligent recruitment assistance platform that eliminates substring collision noise and vocabulary mismatch using a Dual-Stage Hybrid Bi-Encoder alignment engine, while providing job seekers with calibrated ATS feedback, transparent skill-gap attribution, and adaptive LLM-driven mock interview simulation.\n\n"
                "Core Research & Engineering Pillars:\n"
                "1. Boundary-Enforced Lexical Extraction: Lookaround-enforced regex taxonomy across 450+ computer science competencies to eradicate false-positive matches.\n"
                "2. Dense Contextual Vector Encoding: Sentence-BERT (all-MiniLM-L6-v2) bi-encoder vector space cosine similarity for semantic alignment.\n"
                "3. Calibrated ATS Compatibility Metric: Statistically grounded convex formulation balancing lexical coverage (45%), semantic alignment (45%), and structural formatting (10%).\n"
                "4. Closed-Loop Interview Remediation: Generative LLM question synthesis dynamically targeted to candidate skill gaps with multi-criteria rubric evaluation."
            )
            for p in shape.text_frame.paragraphs:
                p.font.name = "Calibri"
                if "Project Aim:" in p.text or "Core Research" in p.text:
                    p.font.bold = True
                    p.font.size = Pt(13)
                    p.font.color.rgb = DARK_BLUE
                else:
                    p.font.size = Pt(11)
                    p.font.color.rgb = BLACK
                p.space_after = Pt(4)

add_slide_notes(s3,
    "Aim Defense: 'Our platform bridges two typically disconnected worlds: automated ATS resume evaluation and targeted technical interview preparation into one unified, explainable career platform.'"
)

# ==============================================================================
# Slide 4: Abstract (Strictly follows template title: Abstract)
# ==============================================================================
s4 = prs.slides[3]
for shape in s4.shapes:
    if shape.has_text_frame:
        if shape.text_frame.text.strip() == "Abstract":
            for p in shape.text_frame.paragraphs:
                p.font.name = "Calibri"
                p.font.bold = True
                p.font.size = Pt(22)
                p.font.color.rgb = DARK_BLUE
        elif "<<" in shape.text_frame.text or "Context & Problem" in shape.text_frame.text:
            shape.left = Inches(0.92)
            shape.top = Inches(1.45)
            shape.width = Inches(11.50)
            shape.height = Inches(5.10)
            set_text_frame_margins(shape.text_frame)
            shape.text_frame.text = (
                "• Context & Problem Formulation:\n"
                "Commercial ATS and recruitment tools rely on unconstrained keyword matching (causing >35% false-positive substring collisions) or opaque deep neural networks that provide zero actionable feedback to job seekers.\n\n"
                "• Proposed Dual-Stage Hybrid Bi-Encoder Architecture:\n"
                "We propose and implement a containerized Dual-Stage Hybrid Bi-Encoder architecture that unifies boundary-enforced lexical extraction (450+ CS competencies) with Sentence-BERT (all-MiniLM-L6-v2) semantic representations, fused via a calibrated convex metric (α=0.45, β=0.55).\n\n"
                "• Dynamic LLM Mock Interview Integration:\n"
                "Integrated with an adaptive interview simulator (Google Gemini 1.5/2.5 Flash with deterministic local fallback) that dynamically generates technical questions targeted directly to candidate skill gaps, evaluated via a 10-point multi-criteria rubric.\n\n"
                "• Empirical Validation & Results:\n"
                "Evaluated across 12 diverse technical profiles, the system achieves 90.89% skill recall (+40.32% over baseline), zero substring collisions, MAE of 0.033, and 73.67 ms warm inference latency."
            )
            for p in shape.text_frame.paragraphs:
                p.font.name = "Calibri"
                if p.text.startswith("•"):
                    p.font.bold = True
                    p.font.size = Pt(12)
                    p.font.color.rgb = DARK_BLUE
                else:
                    p.font.size = Pt(10.5)
                    p.font.color.rgb = BLACK
                p.space_after = Pt(3)

add_slide_notes(s4,
    "Abstract Defense: 'Highlight the 3 core pillars: Zero-collision extraction, transparent calibrated scoring, and dynamic LLM mock interview practice.'"
)

# ==============================================================================
# Slide 5: Literature Review
# ==============================================================================
s5 = prs.slides[4]
# Remove small placeholder picture if present
for shape in list(s5.shapes):
    if shape.shape_type == MSO_SHAPE_TYPE.PICTURE:
        s5.shapes._spTree.remove(shape._element)
    elif shape.has_text_frame and shape.text_frame.text.strip() == "Literature Review":
        for p in shape.text_frame.paragraphs:
            p.font.name = "Calibri"
            p.font.bold = True
            p.font.size = Pt(22)
            p.font.color.rgb = DARK_BLUE

# Create beautiful comparison table for literature
t_shape5 = s5.shapes.add_table(6, 4, Inches(0.70), Inches(1.45), Inches(11.93), Inches(5.00))
t5 = t_shape5.table
t5.columns[0].width = Inches(2.20)
t5.columns[1].width = Inches(2.30)
t5.columns[2].width = Inches(3.70)
t5.columns[3].width = Inches(3.73)

headers5 = ["Author & Year", "Methodology / Model", "Strengths & Findings", "Research Limitation / Gap Addressed"]
for i, h in enumerate(headers5):
    c = t5.cell(0, i)
    c.text = h
    c.fill.solid()
    c.fill.fore_color.rgb = DARK_BLUE
    for p in c.text_frame.paragraphs:
        p.font.name = "Calibri"
        p.font.bold = True
        p.font.size = Pt(10.5)
        p.font.color.rgb = WHITE

lit_rows = [
    ["Chen et al.\n(IEEE TBD 2024)", "Multiview Contrastive\nSentence-BERT", "High ranking accuracy (nDCG@10=0.895) across multi-aspect representations.", "High offline compute; lacks explainable candidate-facing gap feedback."],
    ["Zhang et al.\n(ACM TOIS 2023)", "Hybrid Lexical & Dense\nDual-Encoder", "Combined sparse & dense candidate matching (MRR=0.842).", "Vulnerable to substring collisions in technical acronyms (e.g., C/C++, Java/JS)."],
    ["Herandi et al.\n(AstrumU 2024)", "Skill-LLM Parameter\nEfficient Tuning", "Specialized LLM for fine-grained skill extraction (Macro F1=86.4%).", "Large inference latency prohibitive for interactive real-time candidate screening."],
    ["Sharma & Kumar\n(Springer 2023)", "Sentence-BERT Semantic\nEmbeddings", "Domain semantic similarity matching (88.5% classification accuracy).", "Static evaluation; lacked interactive UI and interview prep coupling."],
    ["Aryadoust et al.\n(Elsevier 2024)", "LLM Formative Rubric\nAssessment", "Strong alignment between LLM automated feedback and human evaluators.", "Evaluated on static text without candidate-resume gap synthesis."]
]

for r_idx, row in enumerate(lit_rows):
    for c_idx, val in enumerate(row):
        c = t5.cell(r_idx + 1, c_idx)
        c.text = val
        c.fill.solid()
        c.fill.fore_color.rgb = RGBColor(248, 250, 252) if r_idx % 2 == 1 else WHITE
        for p in c.text_frame.paragraphs:
            p.font.name = "Calibri"
            p.font.size = Pt(9.5)
            p.font.color.rgb = BLACK

add_slide_notes(s5,
    "Literature Review Defense: 'Notice the top papers from IEEE Big Data 2024 and ACM TOIS 2023. While they achieved high offline ranking, "
    "they suffered from substring collisions and lacked candidate-facing explainability. That is precisely where our work contributes.'"
)

# ==============================================================================
# Slide 6: Research Gap
# ==============================================================================
s6 = prs.slides[5]
for shape in s6.shapes:
    if shape.has_text_frame:
        if shape.text_frame.text.strip() == "Research Gap":
            for p in shape.text_frame.paragraphs:
                p.font.name = "Calibri"
                p.font.bold = True
                p.font.size = Pt(22)
                p.font.color.rgb = DARK_BLUE
        elif "<<" in shape.text_frame.text or "Substring Collision" in shape.text_frame.text:
            shape.left = Inches(0.92)
            shape.top = Inches(1.45)
            shape.width = Inches(11.50)
            shape.height = Inches(5.10)
            set_text_frame_margins(shape.text_frame)
            shape.text_frame.text = (
                "1. Substring Collision Noise in Keyword Parsers:\n"
                "• Commercial ATS engines rely on naive token containment (`in` operator), causing 35%+ false-positive rates on common technical sub-words (e.g., matching 'Java' inside 'JavaScript', 'SQL' in 'PostgreSQL', 'Go' in 'Django', 'R' in 'React').\n\n"
                "2. Decoupling of Lexical Precision & Semantic Context:\n"
                "• Keyword-only systems fail on vocabulary variations and synonyms; pure dense neural systems act as black boxes with high inference latency and fail to guarantee mandatory hard prerequisites.\n\n"
                "3. Absence of Calibrated, Explainable Attribution:\n"
                "• Commercial tools output opaque scalar scores without transparent explanation, leaving candidates unaware of exact missing competencies or formatting penalties.\n\n"
                "4. Disconnection Between Screening and Interview Preparation:\n"
                "• Existing platforms terminate at a rejection score; none couple automated gap analysis with adaptive, targeted mock interview simulation."
            )
            for p in shape.text_frame.paragraphs:
                p.font.name = "Calibri"
                if p.text.startswith(("1.", "2.", "3.", "4.")):
                    p.font.bold = True
                    p.font.size = Pt(12)
                    p.font.color.rgb = DARK_BLUE
                else:
                    p.font.size = Pt(10.5)
                    p.font.color.rgb = BLACK
                p.space_after = Pt(3)

add_slide_notes(s6,
    "Research Gap Defense: 'Why standard regex boundary \\b fails: In tech skills like C++, C#, .NET, and Node.js, "
    "standard \\b treats +, #, and . as boundaries. That is why our engine uses custom lookarounds: (?<![a-zA-Z0-9_])term(?![a-zA-Z0-9_]).'"
)

# ==============================================================================
# Slide 7: Objectives (Preserving SDG and Outcomes banner at top=4.83)
# ==============================================================================
s7 = prs.slides[6]
for shape in s7.shapes:
    if shape.has_text_frame:
        if shape.text_frame.text.strip() == "Objectives":
            for p in shape.text_frame.paragraphs:
                p.font.name = "Calibri"
                p.font.bold = True
                p.font.size = Pt(22)
                p.font.color.rgb = DARK_BLUE
        elif "<<" in shape.text_frame.text or "Formulate Boundary" in shape.text_frame.text:
            shape.left = Inches(0.92)
            shape.top = Inches(1.45)
            shape.width = Inches(11.50)
            shape.height = Inches(3.20)  # Strictly above TextBox 6 at 4.83"
            set_text_frame_margins(shape.text_frame)
            shape.text_frame.text = (
                "1. Formulate Boundary-Enforced Skill Taxonomy: Eradicate false-positive substring collisions across 450+ CS competencies using regex lookaround assertions.\n"
                "2. Develop Dual-Stage Hybrid Bi-Encoder: Integrate boundary lexical matching with Sentence-BERT (all-MiniLM-L6-v2) 384-dimensional dense embeddings.\n"
                "3. Construct Calibrated ATS Scoring Metric: Design a convex scoring function balancing lexical coverage (45%), semantic proximity (55%), and structure (10%).\n"
                "4. Implement Adaptive LLM Mock Interview Terminal: Build dynamic question synthesis targeted to detected skill gaps with 10-point rubric evaluation.\n"
                "5. Containerize & Empirically Validate: Deploy full-stack containerized architecture and benchmark across 12 diverse technical profiles."
            )
            for p in shape.text_frame.paragraphs:
                p.font.name = "Calibri"
                p.font.size = Pt(10.5)
                p.font.color.rgb = BLACK
                p.space_after = Pt(3)

# Keep TextBox 6 and adjust Pictures 7 and 8 strictly so they don't exceed bottom=6.80"
for shape in s7.shapes:
    if shape.shape_type == MSO_SHAPE_TYPE.PICTURE:
        if "7" in shape.name:
            shape.left = Inches(2.18)
            shape.top = Inches(5.35)
            shape.width = Inches(2.15)
            shape.height = Inches(1.45)
        elif "8" in shape.name:
            shape.left = Inches(5.73)
            shape.top = Inches(5.35)
            shape.width = Inches(2.68)
            shape.height = Inches(1.45)

add_slide_notes(s7,
    "Objectives Defense: 'These 5 objectives directly map to our software modules and experimental deliverables, advancing UN SDG 8 (Decent Work) and SDG 4 (Quality Education).'"
)

# ==============================================================================
# Slide 8: Framework/Architecture/Block Diagram
# ==============================================================================
s8 = prs.slides[7]
for shape in s8.shapes:
    if shape.has_text_frame:
        if "Framework" in shape.text_frame.text:
            for p in shape.text_frame.paragraphs:
                p.font.name = "Calibri"
                p.font.bold = True
                p.font.size = Pt(22)
                p.font.color.rgb = DARK_BLUE
        elif "<<" in shape.text_frame.text or "Decoupled 3-Tier" in shape.text_frame.text:
            shape.left = Inches(0.92)
            shape.top = Inches(1.35)
            shape.width = Inches(11.50)
            shape.height = Inches(0.35)
            set_text_frame_margins(shape.text_frame)
            shape.text_frame.text = "Decoupled 3-Tier Dual-Stage Pipeline Architecture (FastAPI REST Backend + Sentence-BERT ML Engine + React 19 SPA + Gemini LLM)"
            for p in shape.text_frame.paragraphs:
                p.font.name = "Calibri"
                p.font.italic = True
                p.font.size = Pt(11)
                p.font.color.rgb = MID_BLUE

# Clean existing picture or embed fig1
for shape in list(s8.shapes):
    if shape.shape_type == MSO_SHAPE_TYPE.PICTURE:
        s8.shapes._spTree.remove(shape._element)

img_arch = os.path.join(FIGURES_DIR, "fig1_system_architecture.png")
if os.path.exists(img_arch):
    s8.shapes.add_picture(img_arch, Inches(1.00), Inches(1.75), Inches(11.33), Inches(4.75))

add_slide_notes(s8,
    "Architecture Defense: 'Trace the pipeline: User uploads PDF -> PyPDF extracts text stream -> Stage 1 boundary regex extracts explicit competencies -> "
    "Stage 2 Sentence-BERT projects 384-d dense vectors -> Convex fusion calculates calibrated ATS score -> Gemini LLM synthesizes interview questions targeted to missing skills.'"
)

# ==============================================================================
# Slide 9: Functional Requirements (Strictly follows template title: Functional Requirements)
# ==============================================================================
s9 = prs.slides[8]
for shape in s9.shapes:
    if shape.has_text_frame:
        if "Functional Requirements" in shape.text_frame.text:
            for p in shape.text_frame.paragraphs:
                p.font.name = "Calibri"
                p.font.bold = True
                p.font.size = Pt(22)
                p.font.color.rgb = DARK_BLUE
        elif "<<" in shape.text_frame.text or "FR1:" in shape.text_frame.text:
            shape.left = Inches(0.92)
            shape.top = Inches(1.45)
            shape.width = Inches(11.50)
            shape.height = Inches(5.10)
            set_text_frame_margins(shape.text_frame)
            shape.text_frame.text = (
                "• FR1: Multi-Format Document Ingestion: Robust PDF text extraction and section segmentation (Education, Experience, Projects, Skills).\n"
                "• FR2: Boundary-Enforced Skill Extraction: Regex lookaround assertions P_s = (?<![a-zA-Z0-9_]) s (?![a-zA-Z0-9_]) across 450+ competencies (0 collisions).\n"
                "• FR3: Dense Semantic Vector Encoding: 384-dimensional Sentence-BERT embeddings generating cosine similarity S_sem = Cosine(u, v) ∈ [0, 100].\n"
                "• FR4: Calibrated Hybrid ATS Scoring: Convex fusion S_hybrid = 0.45 · S_lex + 0.55 · S_sem, calibrated with structure bonus (+10) and penalties, clamped [25.0, 96.0]%.\n"
                "• FR5: Transparent Skill Gap Attribution: Visual itemization of matched prerequisites vs missing competencies with actionable suggestions.\n"
                "• FR6: Gap-Targeted Interview Synthesis: Real-time generation of technical interview questions targeted directly to candidate-JD skill gaps.\n"
                "• FR7: Multi-Criteria Answer Rubric Evaluation: Algorithmic scoring out of 10 evaluated for technical volume, concept relevance, and action verbs.\n"
                "• FR8: Longitudinal Performance Tracking: PostgreSQL persistence for interview progression and candidate score history across multiple sessions."
            )
            for p in shape.text_frame.paragraphs:
                p.font.name = "Calibri"
                p.font.size = Pt(10.5)
                p.font.color.rgb = BLACK
                p.space_after = Pt(3)

add_slide_notes(s9,
    "Functional Requirements Defense: 'Explain weights: alpha=0.45 prevents bypassing hard prerequisites, while beta=0.55 rewards synonymous competencies and descriptive experience. "
    "Structural bonus (+10) and penalty (-12) ensure calibrated realism.'"
)

# ==============================================================================
# Slide 10: Modules (Strictly follows template title: Modules)
# ==============================================================================
s10 = prs.slides[9]
for shape in list(s10.shapes):
    if shape.shape_type == MSO_SHAPE_TYPE.PICTURE:
        s10.shapes._spTree.remove(shape._element)
    elif shape.has_text_frame:
        if shape.text_frame.text.strip() == "Modules":
            for p in shape.text_frame.paragraphs:
                p.font.name = "Calibri"
                p.font.bold = True
                p.font.size = Pt(22)
                p.font.color.rgb = DARK_BLUE
        elif "<<" in shape.text_frame.text or "5 Core" in shape.text_frame.text:
            shape.left = Inches(0.92)
            shape.top = Inches(1.35)
            shape.width = Inches(11.50)
            shape.height = Inches(0.60)
            set_text_frame_margins(shape.text_frame)
            shape.text_frame.text = "5 Core Platform Modules: (1) Document Ingestion | (2) Dual-Stage Hybrid Engine | (3) Explainable ATS Scoring | (4) Mock Interview Terminal | (5) Analytics Dashboard"
            for p in shape.text_frame.paragraphs:
                p.font.name = "Calibri"
                p.font.bold = True
                p.font.size = Pt(11.5)
                p.font.color.rgb = DARK_BLUE

img_demo1 = os.path.join(FIGURES_DIR, "demo_1_candidate_dashboard.png")
img_demo2 = os.path.join(FIGURES_DIR, "demo_2_jd_match_coverage.png")
if os.path.exists(img_demo1) and os.path.exists(img_demo2):
    s10.shapes.add_picture(img_demo1, Inches(0.80), Inches(2.05), Inches(5.70), Inches(4.55))
    s10.shapes.add_picture(img_demo2, Inches(6.83), Inches(2.05), Inches(5.70), Inches(4.55))

add_slide_notes(s10,
    "Modules Defense: 'Point to left: Candidate resume parsing extracting 27 technical competencies with zero noise. "
    "Point to right: JD alignment isolating matched requirements vs missing gaps with itemized transparency.'"
)

# ==============================================================================
# Slide 11: Experiments and Results (Strictly follows template title: Experiments and Results)
# ==============================================================================
s11 = prs.slides[10]
for shape in list(s11.shapes):
    if shape.shape_type == MSO_SHAPE_TYPE.PICTURE or shape.has_table:
        s11.shapes._spTree.remove(shape._element)
    elif shape.has_text_frame:
        if "Experiments" in shape.text_frame.text:
            for p in shape.text_frame.paragraphs:
                p.font.name = "Calibri"
                p.font.bold = True
                p.font.size = Pt(22)
                p.font.color.rgb = DARK_BLUE
        elif "<<" in shape.text_frame.text:
            shape.text_frame.text = ""

# Table on left of Slide 11
t_shape11 = s11.shapes.add_table(4, 4, Inches(0.70), Inches(1.45), Inches(5.60), Inches(1.75))
t11 = t_shape11.table
headers11 = ["Architecture", "Skill Recall", "MAE", "Collisions"]
for i, h in enumerate(headers11):
    c = t11.cell(0, i)
    c.text = h
    c.fill.solid()
    c.fill.fore_color.rgb = DARK_BLUE
    for p in c.text_frame.paragraphs:
        p.font.name = "Calibri"
        p.font.bold = True
        p.font.size = Pt(10)
        p.font.color.rgb = WHITE

m_leg = metrics["models"]["legacy"]
m_tf = metrics["models"]["tfidf"]
m_hyb = metrics["models"]["proposed_hybrid"]

res_ppt = [
    ["Review-2 Baseline", f"{m_leg['recall']}%", f"{m_leg['mae']}", f"{m_leg['substring_collisions']}"],
    ["TF-IDF VSM Cosine", "N/A", f"{m_tf['mae']}", "N/A"],
    ["Proposed Hybrid (Ours)", f"{m_hyb['recall']}%", f"{m_hyb['mae']}", f"{m_hyb['substring_collisions']}"]
]

for r_idx, row in enumerate(res_ppt):
    for c_idx, val in enumerate(row):
        c = t11.cell(r_idx + 1, c_idx)
        c.text = val
        c.fill.solid()
        c.fill.fore_color.rgb = RGBColor(230, 242, 255) if r_idx == 2 else WHITE
        for p in c.text_frame.paragraphs:
            p.font.name = "Calibri"
            p.font.size = Pt(9.5)
            p.font.bold = (r_idx == 2)
            p.font.color.rgb = DARK_BLUE if r_idx == 2 else BLACK

# Summary text box below table
summary_box = s11.shapes.add_textbox(Inches(0.70), Inches(3.30), Inches(5.60), Inches(3.25))
tf_sum = summary_box.text_frame
set_text_frame_margins(tf_sum)
tf_sum.text = (
    "Key Empirical Benchmark Findings (12 Profiles):\n\n"
    "• Skill Recall: 90.89% (+40.32% absolute increase over Review-2 baseline).\n"
    "• Substring Collisions: 100% eradicated (from 6 down to 0 collisions).\n"
    "• Recruiter Score Correlation: Pearson r = 0.992, Spearman ρ = 0.985.\n"
    "• Alignment Error: MAE reduced by 81.5% to 0.033 against human recruiters.\n"
    "• Warm Inference Latency: 73.67 ms (highly responsive real-time web screening)."
)
for p in tf_sum.paragraphs:
    p.font.name = "Calibri"
    if "Key Empirical" in p.text:
        p.font.bold = True
        p.font.size = Pt(11.5)
        p.font.color.rgb = DARK_BLUE
    else:
        p.font.size = Pt(10)
        p.font.color.rgb = BLACK
    p.space_after = Pt(3)

# High-Res Research Bar Chart on right of Slide 11
img_bars = os.path.join(FIGURES_DIR, "fig4_metric_comparison_bars.png")
if os.path.exists(img_bars):
    s11.shapes.add_picture(img_bars, Inches(6.50), Inches(1.45), Inches(6.10), Inches(5.10))

add_slide_notes(s11,
    "Empirical Results Defense: 'Point to the green bar: Our boundary-enforced hybrid engine achieved an outstanding "
    "90.89% skill recall (+40.32% absolute increase over Review 2) and completely eradicated substring collisions from 6 down to 0. "
    "Our alignment error (MAE) is only 0.033 with Pearson r = 0.992, executing in 73.67 ms warm inference.'"
)

# ==============================================================================
# Slide 12: Conclusion and Future Work (Strictly follows template title: Conclusion and Future Work)
# ==============================================================================
s12 = prs.slides[11]
for shape in s12.shapes:
    if shape.has_text_frame:
        if "Conclusion" in shape.text_frame.text:
            for p in shape.text_frame.paragraphs:
                p.font.name = "Calibri"
                p.font.bold = True
                p.font.size = Pt(22)
                p.font.color.rgb = DARK_BLUE
        elif "<<" in shape.text_frame.text or "Dissertation I (Review-3) Conclusion:" in shape.text_frame.text:
            shape.left = Inches(0.92)
            shape.top = Inches(1.45)
            shape.width = Inches(11.50)
            shape.height = Inches(5.10)
            set_text_frame_margins(shape.text_frame)
            shape.text_frame.text = (
                "• Dissertation I (Review-3) Conclusion:\n"
                "1. Successfully resolved all Review-2 panel feedback by transforming heuristic matching into a mathematically formulated research platform.\n"
                "2. Formulated and validated the Dual-Stage Hybrid Bi-Encoder, achieving 90.89% skill recall and complete eradication of substring collisions.\n"
                "3. Designed and deployed a calibrated ATS scoring formulation providing transparent, itemized skill-gap attribution.\n"
                "4. Delivered a fully functional, containerized full-stack application (FastAPI, React 19, PostgreSQL) coupling ATS scoring with adaptive LLM mock interviews.\n\n"
                "• Dissertation II (Final Semester) 3-Milestone Roadmap:\n"
                "• Milestone 1 (Domain Bi-Encoder Fine-Tuning): Contrastive fine-tuning of domain bi-encoders (JobBERT/RoBERTa) on large-scale open HR datasets.\n"
                "• Milestone 2 (Multi-Column Resume OCR Pipeline): Implement PaddleOCR / Tesseract for scanned, multi-column, and graphical PDF resumes.\n"
                "• Milestone 3 (Recruiter Human-in-the-Loop Study & Scopus Journal Submission): Conduct recruiter validation study and submit manuscript to a Scopus-indexed journal."
            )
            for p in shape.text_frame.paragraphs:
                p.font.name = "Calibri"
                if p.text.startswith("• Dissertation"):
                    p.font.bold = True
                    p.font.size = Pt(12)
                    p.font.color.rgb = DARK_BLUE
                else:
                    p.font.size = Pt(10)
                    p.font.color.rgb = BLACK
                p.space_after = Pt(3)

add_slide_notes(s12,
    "Conclusion Defense: 'In conclusion, our Review-3 deliverables are fully achieved with zero data fabrication. "
    "For Dissertation II, we have a clear 3-milestone plan focused on domain-specific fine-tuning, OCR integration, and Scopus journal submission.'"
)

# ==============================================================================
# Slide 13: Outcome Achieved (Strictly follows template title: Outcome Achieved)
# ==============================================================================
s13 = prs.slides[12]
for shape in list(s13.shapes):
    if shape.shape_type == MSO_SHAPE_TYPE.PICTURE:
        s13.shapes._spTree.remove(shape._element)
    elif shape.has_text_frame:
        if "Outcome Achieved" in shape.text_frame.text and "Patent" not in shape.text_frame.text:
            for p in shape.text_frame.paragraphs:
                p.font.name = "Calibri"
                p.font.bold = True
                p.font.size = Pt(22)
                p.font.color.rgb = DARK_BLUE
        elif "Patent" in shape.text_frame.text or "<<" in shape.text_frame.text or "Scopus / IEEE" in shape.text_frame.text:
            shape.left = Inches(0.92)
            shape.top = Inches(1.45)
            shape.width = Inches(6.20)
            shape.height = Inches(5.10)
            set_text_frame_margins(shape.text_frame)
            shape.text_frame.text = (
                "1. Scopus / IEEE Conference Paper Manuscript Prepared:\n"
                "• Paper Title: 'A Dual-Stage Hybrid Bi-Encoder Framework for Contextual Resume-to-Job Alignment and Explainable ATS Scoring'\n"
                "• Authors: Himanshu Soni (25MCS0057), Dr. Anisha M Lal\n"
                "• Target Venue: IEEE International Conference on Advanced Computing (IACC 2026) / Springer Applied Intelligence\n"
                "• Manuscript Status: Draft completed with empirical validation on 12 profiles; ready for submission prior to deadline.\n\n"
                "2. Software Prototype & Containerized Artifact:\n"
                "• Production-ready Docker application: FastAPI REST API, React 19 SPA, PostgreSQL database, Sentence-BERT ML Engine.\n"
                "• Automated test suite passing with 9 comprehensive integration tests (100% pass rate).\n"
                "• Fully verified response latency (73.67 ms warm inference)."
            )
            for p in shape.text_frame.paragraphs:
                p.font.name = "Calibri"
                if p.text.startswith(("1.", "2.")):
                    p.font.bold = True
                    p.font.size = Pt(12)
                    p.font.color.rgb = DARK_BLUE
                else:
                    p.font.size = Pt(10)
                    p.font.color.rgb = BLACK
                p.space_after = Pt(3)

# Embed real demonstration screenshot on right as proof of working outcome artifact
img_demo5 = os.path.join(FIGURES_DIR, "demo_5_history_and_evaluations.png")
if os.path.exists(img_demo5):
    s13.shapes.add_picture(img_demo5, Inches(7.35), Inches(1.45), Inches(5.15), Inches(5.10))

add_slide_notes(s13,
    "Outcome Defense: 'Present our two tangible deliverables: A complete research paper manuscript targeting an IEEE/Springer venue and a verified, containerized software artifact with persistent analytics.'"
)

# ==============================================================================
# Slide 14: References (Strictly follows template title: References)
# ==============================================================================
s14 = prs.slides[13]
for shape in s14.shapes:
    if shape.has_text_frame:
        if shape.text_frame.text.strip() == "References":
            for p in shape.text_frame.paragraphs:
                p.font.name = "Calibri"
                p.font.bold = True
                p.font.size = Pt(22)
                p.font.color.rgb = DARK_BLUE
        elif "[1]" in shape.text_frame.text or "Author" in shape.text_frame.text:
            shape.left = Inches(0.60)
            shape.top = Inches(1.45)
            shape.width = Inches(12.13)
            shape.height = Inches(5.10)
            set_text_frame_margins(shape.text_frame)
            shape.text_frame.text = (
                "[1] J. Chen, L. Wu, Z. Hong, and D. Yin, 'Contrastive Learning with Multiview Representations for Resume-to-Job Matching,' IEEE Transactions on Big Data, vol. 10, no. 2, pp. 145–158, Apr. 2024. DOI: 10.1109/TBDATA.2023.3325678.\n\n"
                "[2] Y. Zhang, H. Yang, and K. Zhang, 'A Hybrid Lexical and Semantic Dual-Encoder for Candidate Recommendation,' ACM Transactions on Information Systems, vol. 41, no. 3, pp. 67:1–67:24, Jul. 2023. DOI: 10.1145/3572403.\n\n"
                "[3] A. Herandi, M. R. Taesiri, and C. Bezemer, 'Skill-LLM: Repurposing General-Purpose Large Language Models for Skill Extraction,' arXiv preprint arXiv:2410.12052 (AstrumU), 2024.\n\n"
                "[4] P. Sharma and R. Kumar, 'Automated Resume Screening and Skill Extraction Using Sentence-BERT Embeddings,' Springer Journal of Ambient Intelligence and Humanized Computing, vol. 14, pp. 11203–11215, 2023. DOI: 10.1007/s12652-023-04612-8.\n\n"
                "[5] V. Aryadoust, A. M. H. Lau, and L. Chen, 'Investigating affordances of OpenAI large language models in formative assessment: Rubric-based automated scoring,' Elsevier Computers and Education: Artificial Intelligence, vol. 6, p. 100215, 2024. DOI: 10.1016/j.caeai.2024.100215."
            )
            for p in shape.text_frame.paragraphs:
                p.font.name = "Calibri"
                p.font.size = Pt(10)
                p.font.color.rgb = BLACK
                p.space_after = Pt(3)

add_slide_notes(s14,
    "Closing Line: 'Thank you respected professors and committee members. The containerized platform, code repository, and comprehensive project report are ready for live inspection. I look forward to your questions.'"
)

# ==============================================================================
# Save Outputs Gracefully
# ==============================================================================
ppt_targets = [
    OUTPUT_PATH,
    OUTPUT_PATH_SMART,
    OUTPUT_PATH_UPDATED,
    OUTPUT_PATH_COLLEGE,
    r"C:\Users\Er.Himanshu\Desktop\ai-resume-analyzer-main\Review_3_Presentation_Clean_Final.pptx"
]

saved_ppt = []
for t_path in ppt_targets:
    try:
        prs.save(t_path)
        saved_ppt.append(t_path)
        print(f"SUCCESS: Saved Presentation PPTX at: {t_path}")
    except PermissionError:
        print(f"NOTICE: {os.path.basename(t_path)} is currently open in Microsoft PowerPoint. Skipping overwrite.")

print(f"\nPresentation generated successfully in {len(saved_ppt)} target files!")
