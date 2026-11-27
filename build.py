import re,urllib.parse
s=open('src/index.html').read()
s=re.sub(r'\{\{wa:(.*?)\}\}',lambda m:'https://wa.me/919608958839?text='+urllib.parse.quote(m.group(1),safe=''),s)
open('index.html','w').write(s)
