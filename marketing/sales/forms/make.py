import io
from pypdf import PdfReader, PdfWriter
from pypdf.generic import NameObject, ArrayObject
from reportlab.pdfgen import canvas
from reportlab.lib.colors import black, Color
orig=PdfReader('orig.pdf'); pg=orig.pages[0]
links=[a.get_object() for a in pg['/Annots'] if a.get_object().get('/Subtype')=='/Link']
buf=io.BytesIO(); c=canvas.Canvas(buf,pagesize=(612,792)); af=c.acroForm
blue=Color(0.05,0.15,0.45)
for name,(x,y) in {'Walt Disney World':(41,699),'Disneyland Resort':(250,701),'Disney Cruise Line':(435,699),
                   'Aulani':(41,662),'Adventures by Disney':(251,662),'National Geographic Expeditions':(435,662)}.items():
    af.checkbox(name=name,x=x+1,y=y+1,size=14,buttonStyle='cross',borderWidth=0,borderColor=None,fillColor=None,textColor=blue,forceBorder=False,tooltip=name)
def tf(name,x,y,w,h,multi=False):
    af.textfield(name=name,tooltip=name,x=x,y=y,width=w,height=h,fontName='Helvetica',fontSize=0 if multi else 11,borderWidth=0,borderColor=None,
                 fillColor=None,textColor=blue,forceBorder=False,fieldFlags='multiline' if multi else '')
# left column: below each label (label bottoms in PDF pts: 597,559,522,485,448)
tf('Reservation Number',38,574,254,21); tf('Lead Guest Name',38,537,254,20); tf('Arrival Date',38,500,254,20)
tf('Departure Date',38,463,254,20); tf('Resort Ship Itinerary',38,410,254,36,True)
# right column
tf('Travel Agency Name',323,575,254,21); tf('Travel Agent Name',323,538,254,20)
for name,x0,ybot in [('Phone',356,523),('Agency CLIA or IATA',412,498),('City',345,473),('State Province',390,448),('Country',362,424)]:
    tf(name,x0,ybot-2,577-x0,15)
tf('Guest Name',132,270,312,16); tf('Date',352,229,108,16)
c.showPage(); c.save(); buf.seek(0)
w=PdfWriter(clone_from=PdfReader(buf))
p=w.pages[0]
clean=orig.pages[0]; 
# drop the old fields from the original before using it as the background
del clean[NameObject('/Annots')]
p.merge_page(clean,over=False)
for l in links:
    from pypdf.annotations import Link
    r=[float(v) for v in l['/Rect']]; w.add_annotation(0,Link(rect=r,url=l['/A']['/URI']))
w.set_need_appearances_writer(True)
w.add_metadata({'/Title':'Booking Transfer Request Form (fillable)'})
w.write('Booking-Transfer-Request-Form-FILLABLE.pdf')
r=PdfReader('Booking-Transfer-Request-Form-FILLABLE.pdf'); print(len(r.get_fields()),'fields')
# test fill
t=PdfWriter(clone_from='Booking-Transfer-Request-Form-FILLABLE.pdf')
t.update_page_form_field_values(t.pages[0],{'Walt Disney World':'/Yes','Reservation Number':'123456789','Lead Guest Name':'Test Guest','Resort Ship Itinerary':'All-Star Music Resort\nStandard Room','Phone':'(555) 555-0100','Agency CLIA or IATA':'00000000','City':'Orlando','State Province':'FL','Country':'USA','Guest Name':'Test Guest','Date':'12/20/2026','Travel Agency Name':'Easy Mouse Trips','Travel Agent Name':'Emilio Fuller','Arrival Date':'12/26/2026','Departure Date':'12/30/2026'},auto_regenerate=False)
t.write('test.pdf')
