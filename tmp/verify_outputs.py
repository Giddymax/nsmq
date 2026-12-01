import pdfplumber
from pathlib import Path
ps=[Path(r'C:\Users\Grainy Palace\OneDrive\Desktop\quiz\output\pdf\Community-Mortuary-Proposal.pdf'),Path(r'C:\Users\Grainy Palace\OneDrive\Desktop\quiz\output\pdf\Community-Mortuary-Investment.pdf')]
for f in ps:
 d=pdfplumber.open(str(f)); t='\n'.join(p.extract_text() or '' for p in d.pages)
 print(f.name,'pages',len(d.pages),'GH₵',t.count('GH₵'),'text chars',len(t))
 print(t[:300].replace('\n',' | '))
 print('has import fee?', 'GH₵ [amount]' in t, 'has development price?', 'GH₵100,000' in t)
