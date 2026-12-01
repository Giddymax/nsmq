from pypdf import PdfReader
from pathlib import Path
root=Path(r'C:\Users\Grainy Palace\OneDrive\Desktop\quiz\output\pdf')
for name in ['Community-Mortuary-Proposal.pdf','Community-Mortuary-Investment.pdf']:
 r=PdfReader(str(root/name)); print(name, 'pages',len(r.pages),'cover logo images',len(r.pages[0].images),'blue headings present', '#0866E9' in str(r.pages[0].get_contents().get_data()))
