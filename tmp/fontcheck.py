from fontTools.ttLib import TTFont
import os
fs=[r'C:\Windows\Fonts\arial.ttf',r'C:\Windows\Fonts\arialbd.ttf',r'C:\Windows\Fonts\calibri.ttf',r'C:\Windows\Fonts\segoeui.ttf',r'C:\Windows\Fonts\Aptos.ttf']
for p in fs:
 try:
  f=TTFont(p); cps=set().union(*[set(t.cmap) for t in f['cmap'].tables]); print(os.path.basename(p),0x20b5 in cps)
 except Exception as e: print(os.path.basename(p),str(e)[:60])
