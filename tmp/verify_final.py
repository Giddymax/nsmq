import pdfplumber
from pathlib import Path
root=Path(r'C:\Users\Grainy Palace\OneDrive\Desktop\quiz\output\pdf')
for name in ['Community-Mortuary-Proposal.pdf','Community-Mortuary-Investment.pdf']:
 with pdfplumber.open(root/name) as d:
  text='\n'.join(p.extract_text() or '' for p in d.pages)
  print(name, 'pages',len(d.pages),'coffin reference', 'coffin' in text.lower(), 'responsive', 'responsive' in text.lower(), 'SEO', 'SEO' in text)
