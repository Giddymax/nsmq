import pdfplumber
p=r'C:\Users\Grainy Palace\OneDrive\Desktop\quiz\output\pdf\Community-Mortuary-Proposal.pdf'
d=pdfplumber.open(p); t='\n'.join(pg.extract_text() or '' for pg in d.pages)
for k in ['Manage income and expenses','live analytics','selected date range, quarter or half-year']:
 print(k, k in t)
print('pages',len(d.pages))
