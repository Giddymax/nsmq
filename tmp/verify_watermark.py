from pypdf import PdfReader
from pathlib import Path
import pdfplumber
root=Path(r'C:\Users\Grainy Palace\OneDrive\Desktop\quiz\output\pdf')
for name in ['Community-Mortuary-Proposal.pdf','Community-Mortuary-Investment.pdf']:
 p=root/name; r=PdfReader(str(p)); print(name,'pages',len(r.pages),'page image counts',[len(x.images) for x in r.pages]);
 with pdfplumber.open(p) as d:
  t='\n'.join(x.extract_text() or '' for x in d.pages); print('characters',len(t),'summary contains financial reports?', 'financial reports and live data analytics' in t)
