#!/usr/bin/env python3
"""Construit les versions hors connexion de Louah HaMitsvot à partir de index.html, textes/ et polices/ :

  <sortie>/www/                    page complète, textes et polices, pour l'application Android
  <sortie>/Louah-HaMitsvot.html    un seul fichier, textes et polices compris : s'ouvre sur n'importe
                                   quel ordinateur ou téléphone, sans connexion, et s'envoie par mail

Usage : python3 mitzvot/outils/construire_hors_ligne.py [sortie] [page] [nom]
  sortie : dossier (par défaut mitzvot/dist) ; page : index.html par défaut (v2/index.html pour la deuxième version) ;
  nom : nom du fichier unique (Louah-HaMitsvot.html par défaut)"""
import base64, json, os, re, shutil, sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'dist'))
PAGE = os.path.join(ROOT, sys.argv[2]) if len(sys.argv) > 2 else os.path.join(ROOT, 'index.html')
NAME = sys.argv[3] if len(sys.argv) > 3 else 'Louah-HaMitsvot.html'
page = open(PAGE, encoding='utf-8').read()

# Polices : on retire Google Fonts (réseau) au profit des fichiers embarqués
start = page.index('<link rel="preconnect"')
end = page.index('</script>', page.index('id="fontsCss"')) + len('</script>')
page = page[:start] + '<!--POLICES-->' + page[end:]
fonts_css = open(os.path.join(ROOT, 'polices', 'polices.css'), encoding='utf-8').read()

def document(head_extra, body):
    return ('<!DOCTYPE html>\n<html lang="fr">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n'
            '<meta name="theme-color" content="#1d4ea6">\n'
            '<style>:root{padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}body{margin:0}img{max-width:100%}[hidden]{display:none!important}</style>\n'
            + head_extra + '</head>\n<body>\n' + body + '\n</body>\n</html>\n')

# 1. Dossier www pour l'application Android
www = os.path.join(OUT, 'www')
shutil.rmtree(www, ignore_errors=True)
os.makedirs(os.path.join(www, 'polices'))
shutil.copytree(os.path.join(ROOT, 'textes'), os.path.join(www, 'textes'))
for f in os.listdir(os.path.join(ROOT, 'polices')):
    shutil.copy(os.path.join(ROOT, 'polices', f), os.path.join(www, 'polices', f))
body = page.replace('<!--POLICES-->', '<link rel="stylesheet" href="polices/polices.css">')
open(os.path.join(www, 'index.html'), 'w', encoding='utf-8').write(document('', body))

# 2. Fichier unique : polices en data: URI, textes dans la page
def inline_font(m):
    data = open(os.path.join(ROOT, 'polices', m.group(1)), 'rb').read()
    return 'url(data:font/woff2;base64,' + base64.b64encode(data).decode() + ')'
css_inline = re.sub(r'url\(([^)]+\.woff2)\)', inline_font, fonts_css)
texts = {}
for f in sorted(os.listdir(os.path.join(ROOT, 'textes'))):
    texts[f] = json.load(open(os.path.join(ROOT, 'textes', f), encoding='utf-8'))
blob = json.dumps(texts, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
body = page.replace('<!--POLICES-->', '<style>' + css_inline + '</style>')
body = re.sub(r'url\("polices/([^"]+\.woff2)"\)', lambda m: inline_font(re.match(r'(.*)', m.group(1))), body)
i = body.index('<script>\n/* ===================== Données')
body = body[:i] + '<script>window.LOUAH_TEXTES=' + blob + ';</script>\n' + body[i:]
single = os.path.join(OUT, NAME)
open(single, 'w', encoding='utf-8').write(document('', body))
print(f'www : {www}\nfichier unique : {single} ({os.path.getsize(single) / 1e6:.1f} Mo)')
