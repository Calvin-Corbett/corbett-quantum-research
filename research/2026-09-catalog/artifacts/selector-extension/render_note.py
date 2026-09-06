#!/usr/bin/env python3
"""Render the research note with ReportLab and typeset math images."""
from pathlib import Path
import html
import re
import io
import matplotlib
matplotlib.use('Agg')
from matplotlib import mathtext
from matplotlib.font_manager import FontProperties
from PIL import Image as PILImage
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, KeepTogether

ROOT = Path(__file__).resolve().parent
TMP = ROOT / 'tmp' / 'pdfs'
TMP.mkdir(parents=True, exist_ok=True)
for name, path in [
    ('Body','/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf'),
    ('BodyBold','/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'),
    ('Sans','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'),
    ('SansBold','/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'),
    ('Mono','/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'),
]:
    pdfmetrics.registerFont(TTFont(name,path))
pdfmetrics.registerFontFamily('Body',normal='Body',bold='BodyBold',italic='Body',boldItalic='BodyBold')
pdfmetrics.registerFontFamily('Sans',normal='Sans',bold='SansBold',italic='Sans',boldItalic='SansBold')
matplotlib.rcParams['mathtext.fontset']='stix'
WIDTH=468
DPI=280
styles={
    'title':ParagraphStyle('title',fontName='SansBold',fontSize=21,leading=26,textColor=colors.HexColor('#142d43'),spaceAfter=13),
    'h2':ParagraphStyle('h2',fontName='SansBold',fontSize=13,leading=17,textColor=colors.HexColor('#142d43'),spaceBefore=15,spaceAfter=8,keepWithNext=True),
    'h3':ParagraphStyle('h3',fontName='SansBold',fontSize=10.5,leading=15,spaceBefore=10,spaceAfter=6,keepWithNext=True),
    'body':ParagraphStyle('body',fontName='Body',fontSize=10.1,leading=16,spaceAfter=8,splitLongWords=False),
    'url':ParagraphStyle('url',fontName='Sans',fontSize=8,leading=12,textColor=colors.HexColor('#205c82'),spaceAfter=7,wordWrap='CJK'),
}
counter=0

def math_image(s,display=False):
    global counter
    counter+=1
    # MathText requires explicit braces where TeX allows a single token.
    s=re.sub(r'\\mathcal\s+([A-Za-z])',r'\\mathcal{\1}',s)
    s=re.sub(r'\\sqrt([0-9])',r'\\sqrt{\1}',s)
    s=s.replace('\\sqrt\\gamma',r'\sqrt{\gamma}')
    s=s.replace('\\frac12',r'\frac{1}{2}')
    path=TMP/f'math_{counter:03}.png'
    size=12 if display else 10.1
    mathtext.math_to_image('$'+s+'$',path,prop=FontProperties(size=size),dpi=DPI,format='png',color='black')
    with PILImage.open(path) as im:
        w,h=im.size
    w,h=w*72/DPI,h*72/DPI
    if w>WIDTH:
        scale=WIDTH/w
        w,h=w*scale,h*scale
    return path,w,h

def inline(s):
    images={}
    def replace(m):
        token=f'MATHPLACEHOLDER{len(images)}TOKEN'
        p,w,h=math_image(m.group(1)+m.group(2))
        images[token]=f'<img src="{p}" width="{w:.3f}" height="{h:.3f}" valign="-2"/>'
        return token
    s=re.sub(r'\$([^$]+)\$([.,;:]?)',replace,s)
    s=html.escape(s)
    s=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',s)
    s=re.sub(r'`(.+?)`',r'<font name="Mono">\1</font>',s)
    for token,tag in images.items():
        s=re.sub(re.escape(token)+r'([.,;:])',lambda m:'<nobr>'+tag+m.group(1)+'</nobr>',s)
        s=s.replace(token,tag)
    return s

story=[]
for block in ROOT.joinpath('flagged_semigroup_note.md').read_text().strip().split('\n\n'):
    block=block.strip()
    if block.startswith('$$') and block.endswith('$$'):
        p,w,h=math_image(block[2:-2],True)
        story += [Spacer(1,3), Image(str(p),width=w,height=h,hAlign='CENTER'),Spacer(1,11)]
    elif block.startswith('### '):
        story.append(Paragraph(inline(block[4:]),styles['h3']))
    elif block.startswith('## '):
        story.append(Paragraph(inline(block[3:]),styles['h2']))
    elif block.startswith('# '):
        story.append(Paragraph(inline(block[2:]),styles['title']))
    elif block.startswith('https://'):
        url=html.escape(block)
        label='GitHub: pinned original repository snapshot' if len(block)>100 else url
        story.append(Paragraph(f'<link href="{url}">{label}</link>',styles['url']))
    else:
        story.append(Paragraph(inline(block.replace('\n',' ')),styles['body']))

def page(canvas,doc):
    canvas.saveState()
    canvas.setStrokeColor(colors.HexColor('#d4dde4'))
    canvas.line(72,746,540,746)
    canvas.setFont('Sans',8)
    canvas.setFillColor(colors.HexColor('#506575'))
    canvas.drawString(72,755,'CORBETT SELECTOR RESEARCH | WORKING EXTENSION')
    canvas.drawString(72,39,'Proof supplied; independent review and novelty assessment pending')
    canvas.drawRightString(540,39,str(doc.page))
    canvas.restoreState()

output=ROOT/'flagged_semigroup_note.pdf'
doc=SimpleDocTemplate(str(output),pagesize=(612,792),leftMargin=72,rightMargin=72,topMargin=65,bottomMargin=62,
                      title='A continuous-time extension of the locality counterexample',
                      author='Calvin Corbett research programme; assistant-assisted working derivation')
doc.build(story,onFirstPage=page,onLaterPages=page)
print(output)
