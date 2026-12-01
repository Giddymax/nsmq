from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether, Image as RLImage
from reportlab.pdfbase.ttfonts import TTFont

from reportlab.pdfbase import pdfmetrics
from reportlab.lib.colors import HexColor

out = r'C:\Users\Grainy Palace\OneDrive\Desktop\quiz\output\pdf\Community-Mortuary-Proposal.pdf'
investment_out = r'C:\Users\Grainy Palace\OneDrive\Desktop\quiz\output\pdf\Community-Mortuary-Investment.pdf'
navy=HexColor('#171717'); teal=HexColor('#0866E9'); pale=HexColor('#EAF2FF'); gray=HexColor('#4B4B4B')
logo_path = r'C:\\Users\\Grainy Palace\\OneDrive\\Desktop\\gptech.jpeg'
pdfmetrics.registerFont(TTFont('Arial', r'C:\\Windows\\Fonts\\arial.ttf'))
pdfmetrics.registerFont(TTFont('Arial-Bold', r'C:\\Windows\\Fonts\\arialbd.ttf'))
styles=getSampleStyleSheet()
for style_name in ['Normal','BodyText','Title','Heading2']:
    styles[style_name].fontName='Arial'
styles.add(ParagraphStyle(name='CoverTitle', parent=styles['Title'], fontName='Arial-Bold', fontSize=25, leading=30, textColor=teal, alignment=TA_LEFT, spaceAfter=8))
styles.add(ParagraphStyle(name='Sub', parent=styles['Normal'], fontSize=13, leading=18, textColor=gray, spaceAfter=8))
styles.add(ParagraphStyle(name='H', parent=styles['Heading2'], fontSize=14, leading=16, textColor=teal, spaceBefore=7, spaceAfter=3, keepWithNext=True))
styles.add(ParagraphStyle(name='Body2', parent=styles['BodyText'], fontSize=9, leading=11.5, spaceAfter=3, textColor=HexColor('#263442')))
styles.add(ParagraphStyle(name='Small2', parent=styles['BodyText'], fontSize=8, leading=10.5, textColor=gray))
styles.add(ParagraphStyle(name='Cell', parent=styles['BodyText'], fontSize=7.8, leading=9.3, textColor=HexColor('#263442')))
styles.add(ParagraphStyle(name='CellHead', parent=styles['BodyText'], fontName='Arial-Bold', fontSize=8.5, leading=11, textColor=colors.white))
styles.add(ParagraphStyle(name='Metric', parent=styles['BodyText'], fontName='Arial-Bold', fontSize=13, leading=16, textColor=teal, alignment=TA_CENTER))

def P(s, st='Body2'): return Paragraph(s, styles[st])
def bullet(s): return P('&bull;&nbsp; '+s)
def table(rows, widths, header=True):
    t=Table(rows, colWidths=widths, repeatRows=1 if header else 0, hAlign='LEFT')
    cmds=[('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),6),('RIGHTPADDING',(0,0),(-1,-1),6),('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5),('GRID',(0,0),(-1,-1),0.35,HexColor('#D7E0E6'))]
    if header: cmds += [('BACKGROUND',(0,0),(-1,0),teal)]
    for i in range(1 if header else 0,len(rows)):
        if i%2: cmds.append(('BACKGROUND',(0,i),(-1,i),HexColor('#F5F8FA')))
    t.setStyle(TableStyle(cmds)); return t

def footer(canvas, doc):
    w,h=A4
    canvas.saveState()
    canvas.setFillAlpha(0.06)
    watermark_size=96*mm
    canvas.drawImage(logo_path,(w-watermark_size)/2,(h-watermark_size)/2,width=watermark_size,height=watermark_size,mask='auto')
    canvas.restoreState()
    canvas.saveState()
    canvas.setStrokeColor(HexColor('#D7E0E6')); canvas.line(18*mm,15*mm,w-18*mm,15*mm)
    canvas.setFont('Arial',7.2); canvas.setFillColor(gray)
    canvas.drawString(18*mm,10*mm,'Grainy Palace Tech  |  www.grainypalacetech.com  |  admin@grainypalacetech.com  |  Phone: 0596871415 / 0552315639  |  WhatsApp: 0596871415')
    canvas.drawRightString(w-18*mm,10*mm,f'{doc.page}')
    canvas.restoreState()

doc=SimpleDocTemplate(out,pagesize=A4,rightMargin=18*mm,leftMargin=18*mm,topMargin=17*mm,bottomMargin=22*mm,title='Community Mortuary Online Multi-Branch Management System Proposal',author='Grainy Palace Tech')
story=[]
logo=RLImage(logo_path,width=30*mm,height=30*mm)
cover=Table([[logo,[P('ONLINE MULTI-BRANCH<br/>MANAGEMENT SYSTEM','CoverTitle'),P('Proposal for Community Mortuary','Sub'),P('Prepared by Grainy Palace Tech  |  1 December 2026','Small2')]]],colWidths=[36*mm,132*mm])
cover.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'MIDDLE'),('LEFTPADDING',(0,0),(-1,-1),0),('RIGHTPADDING',(0,0),(-1,-1),6),('TOPPADDING',(0,0),(-1,-1),0),('BOTTOMPADDING',(0,0),(-1,-1),0)]))
story += [Spacer(1,3*mm),cover,Spacer(1,4*mm)]
metrics=[[P('8 weeks','Metric'),P('8 modules','Metric'),P('5 phases','Metric'),P('6 roles','Metric')]]
t=Table(metrics,colWidths=[42*mm]*4); t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),pale),('BOX',(0,0),(-1,-1),0,colors.white),('TOPPADDING',(0,0),(-1,-1),10),('BOTTOMPADDING',(0,0),(-1,-1),10)])); story += [t,Spacer(1,5*mm)]
story += [P('Proposal summary','H'),P('We propose a secure, cloud-based platform for managing every Community Mortuary branch in one place. It will cover admissions, cold-room occupancy, transfers, billing, inventory, staff access and management reports. The responsive interface will work across phones, tablets and computers, and professional SEO will strengthen the online presence.','Body2'),P('The system replaces separate paper registers and spreadsheets with shared records, controlled access and a traceable history of changes. It also manages income and expenses and provides financial reports and live data analytics, filterable by a selected period, quarter or half-year. A pilot branch will go live before rollout to all branches.','Body2')]
story += [P('What the system includes','H')]
mods=[
[P('Area','CellHead'),P('Included functions','CellHead')],
[P('Branches and access','Cell'),P('Set up branches, rooms, chambers, slots, fees and receipt details. Six roles: super admin, owner, branch manager, accountant, attendant and receptionist. Super admin can view, edit and manage all branches, and delete records by archiving them; other roles have assignment-based branch access.','Cell')],
[P('Admissions and custody','Cell'),P('Record each admission, tag, next of kin, belongings and assigned storage slot. Track occupancy and storage days.','Cell')],
[P('Transfers and release','Cell'),P('Record inter-branch movements with sign-off. Release records require collector ID details, payment status and manager approval, with a printable release form.','Cell')],
[P('Services and payments','Cell'),P('Maintain branch price lists; create itemised invoices; record part payments, receipts and approved discounts; track family balances.','Cell')],
[P('Stock and expenses','Cell'),P('Track chemicals, consumables and fuel by branch, with low-stock alerts. Record and manage operating expenses with approval.','Cell')],
[P('Reports and audit','Cell'),P('Manage income and expenses, and view live analytics for revenue, occupancy, storage days, debts and expenses by branch. Filter reports by a selected date range, quarter or half-year. Export to PDF or Excel; audit history records who changed what and when.','Cell')],
]
story.append(table(mods,[43*mm,125*mm])); story += [Spacer(1,6),P('Printable admissions slips, invoices, receipts and release forms will carry each branch’s details. The interface will support light and dark display.','Small2')]
story += [P('Security and technology','H'),P('The application will use Next.js and React, with Supabase (PostgreSQL) for sign-in and data, and Vercel for hosting. Staff access will be controlled by role; database policies will enforce branch limits for staff, while super admin can manage all branches. Super admin can view, edit and manage every branch, and delete records by archiving them. Deletions remain auditable rather than permanently erasing history; audit entries record the user, time and change. Data will be encrypted in transit and at rest, with backups enabled and secret keys kept off the browser.','Body2'),P('The design will account for Ghana’s Data Protection Act, 2012 (Act 843), with retention and access rules agreed during discovery.','Body2')]
story += [PageBreak(),P('Delivery plan','H'),P('The project takes 8 weeks across five reviewable phases. Community Mortuary receives a working demonstration at each phase end.','Body2')]
phases=[[P('Phase','CellHead'),P('Weeks','CellHead'),P('Deliverables','CellHead')],
[P('1. Discovery and design','Cell'),'1',P('Branch visits; agreed workflows, forms and fees; screen designs and final scope for sign-off.','Cell')],
[P('2. Foundation','Cell'),'2–3',P('Database, security policies, staff sign-in, roles and branch setup; test deployment.','Cell')],
[P('3. Core operations','Cell'),'4–5',P('Admissions, storage slots, transfers, release workflow, billing, payments and receipts.','Cell')],
[P('4. Management tools','Cell'),'6–7',P('Debtors, inventory, expenses, email statements, dashboards, reports and audit viewer.','Cell')],
[P('5. Testing and launch','Cell'),'8',P('Test with branch data, train staff, import existing records, launch a pilot, then roll out to all branches.','Cell')]]
story.append(table(phases,[42*mm,18*mm,108*mm])); story += [P('Project commitments','H'),bullet('Weekly progress updates and a demonstration at each phase end.'),bullet('Source code in a repository owned by Community Mortuary.'),bullet('A written user guide for each role.'),P('Community Mortuary will provide a decision-maker, branch access, current price lists and registers, and phase sign-off within five working days.','Body2')]
investment_cover=Table([[RLImage(logo_path,width=30*mm,height=30*mm),[P('COMMUNITY MORTUARY','CoverTitle'),P('Investment and Running Costs','Sub'),P('Prepared by Grainy Palace Tech  |  1 December 2026','Small2')]]],colWidths=[36*mm,132*mm])
investment_cover.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'MIDDLE'),('LEFTPADDING',(0,0),(-1,-1),0),('RIGHTPADDING',(0,0),(-1,-1),6),('TOPPADDING',(0,0),(-1,-1),0),('BOTTOMPADDING',(0,0),(-1,-1),0)]))
investment_story=[Spacer(1,3*mm),investment_cover,Spacer(1,4*mm),P('Development fee and payment terms','H')]
inv=[[P('Item','CellHead'),P('Amount','CellHead'),P('Payment / timing','CellHead')],
[P('Development (eight modules, up to [number] branches)','Cell'),P('GH₵100,000','Cell'),P('GH₵50,000 before work; GH₵25,000 after Phase 3; GH₵25,000 at go-live.','Cell')],
[P('Staff training (all branches)','Cell'),'Included','Phase 5'],
[P('Optional support and maintenance','Cell'),P('GH₵ [amount] / month','Cell'),'After go-live']]
investment_story.append(table(inv,[62*mm,34*mm,72*mm])); investment_story += [Spacer(1,5),P('Estimated provider costs','H'),P('Approximate current estimates in the proposal: Vercel Pro US$20/month per team member; Supabase Pro US$25/month per project; Resend free at low email volume, then about US$20/month; domain registration is free for the first year; renewal is paid in subsequent years (estimated at US$10–15/year). A typical setup is estimated at US$50–70/month, excluding the domain renewal. Provider prices may change.','Body2'),P('The first 60 days of bug fixes are included. Ongoing support may cover fixes, security updates, backup checks and up to [number] hours of small changes per month. New modules or branches are quoted separately.','Body2')]
investment_story += [P('Support terms','H'),P('The first 60 days of bug fixes are included. Ongoing support may cover fixes, security updates, backup checks and up to [number] hours of small changes per month. New modules or branches are quoted separately.','Body2')]
story += [P('Why Grainy Palace Tech','H'),P('We have built a mortuary management application in Excel and VBA and understand admissions, storage, billing and release workflows. The proposed platform gives Community Mortuary ownership of its code, data and accounts, uses widely supported technology, and tests the rollout at one branch first.','Body2'),P('Next steps','H'),P('1. Confirm branch count, services, fees and priorities.<br/>2. Review and sign the project agreement.<br/>3. Sign off on the scope and schedule; discovery begins the following week.','Body2'),P('A short demonstration of the planned screens can be arranged at your convenience.','Small2')]
doc.build(story,onFirstPage=footer,onLaterPages=footer)
investment_doc=SimpleDocTemplate(investment_out,pagesize=A4,rightMargin=18*mm,leftMargin=18*mm,topMargin=17*mm,bottomMargin=22*mm,title='Community Mortuary Investment and Running Costs',author='Grainy Palace Tech')
investment_doc.build(investment_story,onFirstPage=footer,onLaterPages=footer)
print(out)
print(investment_out)




















