import os

path = r"C:\Users\Er.Himanshu\Desktop\ai-resume-analyzer-main\generate_project_info_pdf.py"
with open(path, "r", encoding="utf-8") as f:
    text = f.read()

replacements = [
    ("\u2014", " - "),    # em-dash
    ("\u2013", "-"),      # en-dash
    ("\u201c", '"'),      # left double quote
    ("\u201d", '"'),      # right double quote
    ("\u2018", "'"),      # left single quote
    ("\u2019", "'"),      # right single quote
    ("\u00b7", "*"),      # middle dot
    ("\u00d7", "x"),      # multiplication sign
    ("\u2208", " in "),   # element of
    ("\u2265", ">="),     # greater than or equal
    ("\u2264", "<="),     # less than or equal
    ("\u03b1", "alpha"),  # alpha
    ("\u03b2", "beta"),   # beta
    ("\u2229", " \u2229 "), # set intersection
    ("\u2216", " \\ "),   # set difference
]

# Specifically replace math symbols with clean text
text = text.replace("\u2229", " intersection ")
text = text.replace("\u2216", " \\ ")
text = text.replace("\u2014", " - ")
text = text.replace("\u2013", "-")
text = text.replace("\u201c", '"')
text = text.replace("\u201d", '"')
text = text.replace("\u2018", "'")
text = text.replace("\u2019", "'")
text = text.replace("\u00b7", "*")
text = text.replace("\u00d7", "x")
text = text.replace("\u2208", " in ")
text = text.replace("\u2265", ">=")
text = text.replace("\u2264", "<=")
text = text.replace("\u03b1", "alpha")
text = text.replace("\u03b2", "beta")

with open(path, "w", encoding="utf-8") as f:
    f.write(text)

print("Updated generate_project_info_pdf.py with clean ASCII-safe text.")
