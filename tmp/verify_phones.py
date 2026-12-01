import pdfplumber
from pathlib import Path
root=Path(r'C:\Users\Grainy Palace\OneDrive\Desktop\quiz\output\pdf')
for name in ['Community-Mortuary-Proposal.pdf','Community-Mortuary-Investment.pdf']:
 with pdfplumber.open(root/name) as d:
  txt='\n'.join(p.extract_text() or '' for p in d.pages)
  print(name,'pages',len(d.pages),'phone', '0596871415' in txt and '0552315639' in txt,'whatsapp','WhatsApp: 0596871415' in txt)
