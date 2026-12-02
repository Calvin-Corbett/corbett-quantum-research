"""Render selector-statement-v3.md to PDF."""
import sys, markdown
from xhtml2pdf import pisa

CSS = """
@page { size: letter; margin: 0.9in 0.85in; @frame footer { -pdf-frame-content: fc; bottom: 0.45in; height: 0.3in; } }
body { font-family: Helvetica, Arial, sans-serif; font-size: 9.6pt; line-height: 1.42; color: #14171a; }
h1 { font-size: 18pt; margin: 0 0 4pt 0; color: #0b0d0f; }
h2 { font-size: 13pt; margin: 16pt 0 5pt 0; padding-bottom: 2pt; border-bottom: 1.1pt solid #c3c9cf; color: #0b0d0f; }
h3 { font-size: 11pt; margin: 12pt 0 3pt 0; }
h3 { color: #1d2226; }
p { margin: 0 0 6pt 0; }
li { margin-bottom: 3pt; }
code { font-family: Courier, monospace; font-size: 8.6pt; background: #f1f3f5; }
blockquote { margin: 6pt 0 6pt 14pt; padding-left: 9pt; border-left: 2.5pt solid #6b7580; color: #2c3238; }
table { width: 100%; border-collapse: collapse; margin: 7pt 0; font-size: 8.3pt; }
th { background: #eceff2; text-align: left; padding: 4pt 5pt; border: 0.6pt solid #b9c0c7; font-weight: bold; }
td { padding: 4pt 5pt; border: 0.6pt solid #ccd2d8; vertical-align: top; }
hr { border: none; border-top: 0.7pt solid #ccd2d8; margin: 12pt 0; }
.footer { font-size: 7.6pt; color: #7a838c; text-align: center; }
"""

src = open("selector-statement-v3.md", encoding="utf-8").read()
body = markdown.markdown(src, extensions=["tables", "sane_lists"])
html = ("<html><head><meta charset='utf-8'><style>%s</style></head><body>%s"
        "<div id='fc' class='footer'>The Selector Problem \u2014 Working Statement v3"
        " &middot; page <pdf:pagenumber> of <pdf:pagecount></div>"
        "</body></html>" % (CSS, body))

with open("selector-statement-v3.pdf", "wb") as f:
    res = pisa.CreatePDF(src=html, dest=f, encoding="utf-8")
print("PDF errors:", res.err)
sys.exit(1 if res.err else 0)
