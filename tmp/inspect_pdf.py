from pypdf import PdfReader
from pathlib import Path
root=Path(r'C:\Users\Grainy Palace\OneDrive\Desktop\quiz\output\pdf')
for name in ['Community-Mortuary-Proposal.pdf','Community-Mortuary-Investment.pdf']:
 r=PdfReader(str(root/name)); print(name,'pages',len(r.pages))
 for i,pg in enumerate(r.pages): print(' page',i+1,'images',len(pg.images),'XObjects',len(pg['/Resources'].get('/XObject',{})))
