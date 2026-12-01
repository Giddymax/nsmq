import pdfplumber
from pathlib import Path
root=Path(r'C:\Users\Grainy Palace\OneDrive\Desktop\quiz\output\pdf')
for name in ['Community-Mortuary-Proposal.pdf','Community-Mortuary-Investment.pdf']:
 d=pdfplumber.open(root/name); t='\n'.join(p.extract_text() or '' for p in d.pages); print(name,'pages',len(d.pages),'text',len(t))
