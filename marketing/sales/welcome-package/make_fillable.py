# base.pdf + fields.json -> Dream-About-Magic-Welcome-Package.pdf (typeable blanks + clickable checkboxes)
import json, io
from reportlab.pdfgen import canvas
from reportlab.lib.colors import Color, white
from pypdf import PdfReader, PdfWriter
K=0.75; PH=792
F=json.load(open('fields.json')); base=PdfReader('base.pdf'); n=len(base.pages)
buf=io.BytesIO(); c=canvas.Canvas(buf,pagesize=(612,792))
plum=Color(42/255,26/255,34/255); rose=Color(184/255,51/255,111/255); clear=Color(1,1,1,alpha=0)
for p in range(n):
    for f in [f for f in F if f['page']==p]:
        x=f['x']*K; w=f['w']*K; h=f['h']*K; y=PH-(f['y']+f['h'])*K
        if f['kind']=='text':
            fh=max(h,16) if not f['multi'] else h
            c.acroForm.textfield(name=f['name'],x=x,y=y+1,width=w,height=fh-2,fontName='Helvetica',fontSize=0 if f['multi'] else 11,
              borderWidth=0,borderColor=None,fillColor=None,textColor=white if f['light'] else plum,forceBorder=False,
              fieldFlags='multiline' if f['multi'] else '')
        else:
            c.acroForm.checkbox(name=f['name'],x=x+1,y=y+1,size=h-2,buttonStyle='check',borderWidth=0,borderColor=None,fillColor=None,textColor=rose,forceBorder=False)
    c.showPage()
c.save(); buf.seek(0)
ov=PdfReader(buf); w=PdfWriter(clone_from=ov)
for i,pg in enumerate(w.pages): pg.merge_page(base.pages[i],over=False)
w.add_metadata({'/Title':'Dream About Magic Vacations: Welcome Package','/Author':'Dream About Magic Vacations'})
w.set_need_appearances_writer(True)
w.write('Dream-About-Magic-Welcome-Package.pdf'); print('ok', len(w.pages))
