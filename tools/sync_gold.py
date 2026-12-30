"""The -gold pages are the same site with the animated gold gradient on. Run after editing index.html or designs.html so both variants stay identical."""
import re,os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
for a in ('index','designs'):
    s=open(a+'.html').read()
    s=s.replace('href="index.html','href="index-gold.html').replace('href="designs.html','href="designs-gold.html')
    s=s.replace('</body>','<script src="assets/vendor/gold-gradient.js?v=20261231" defer></script>\n</body>')
    s=s.replace('<meta name="theme-color"','<meta name="robots" content="noindex">\n<meta name="theme-color"',1)   # same content: search engines keep the main page
    open(a+'-gold.html','w').write(s)
