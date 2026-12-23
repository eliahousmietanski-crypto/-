#!/usr/bin/env python3
"""Construit la deuxième version de Louah HaMitsvot (mitzvot/v2/index.html) : identique à index.html,
avec un choix de langue dans les Réglages. « English » couvre tout l'écran d'un seul message.
L'anglais n'est pas mémorisé : l'application rouvre toujours en français, et trois touches sur le message y ramènent.
Usage : python3 mitzvot/outils/version2.py"""
import os
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
s = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()

def rep(a, b):
    global s
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b)

rep('<title>Louah HaMitsvot</title>', '<title>Louah HaMitsvot 2</title>')
rep('<meta name="claude:search" content="Calendrier des 613 mitsvot',
    '<meta name="claude:search" content="Deuxième version, avec un choix de langue. Calendrier des 613 mitsvot')
rep('''        <div class="pref">
          <h3 id="themeL">Apparence</h3>''', '''        <div class="pref">
          <h3 id="langL">Langue</h3>
          <div class="seg" role="group" aria-labelledby="langL" id="langSeg"><button data-lang="fr" aria-pressed="true">Français</button><button data-lang="en" aria-pressed="false" lang="en">English</button></div>
        </div>
        <div class="pref">
          <h3 id="themeL">Apparence</h3>''')
s += '''
<style>
#nope { position: fixed; inset: 0; z-index: 100; background: var(--bg); color: var(--ink); display: grid; place-items: center; text-align: center;
  padding: max(24px, env(safe-area-inset-top, 0px)) max(16px, env(safe-area-inset-right, 0px)) max(24px, env(safe-area-inset-bottom, 0px)) max(16px, env(safe-area-inset-left, 0px));
  font-family: var(--display); font-weight: 900; font-size: clamp(2.2rem, 10vw, 6rem); line-height: 1.05; text-wrap: balance; -webkit-user-select: none; user-select: none; }
</style>
<div id="nope" role="alert" hidden>Je ne parle pas cette langue, ya ben charmouta</div>
<script>
{
  const nope = document.getElementById("nope");
  const show = on => { nope.hidden = !on; document.documentElement.style.overflow = on ? "hidden" : "";
    document.querySelectorAll("#langSeg button").forEach(b => b.setAttribute("aria-pressed", b.dataset.lang === (on ? "en" : "fr"))); };
  document.querySelectorAll("#langSeg button").forEach(b => b.addEventListener("click", () => show(b.dataset.lang === "en")));
  // Trois touches rapides sur le message : retour au français
  let taps = [];
  nope.addEventListener("click", () => { const t = Date.now(); taps = taps.filter(x => t - x < 1200).concat(t); if (taps.length >= 3) { taps = []; show(false); } });
}
</script>
'''
out = os.path.join(ROOT, 'v2', 'index.html')
open(out, 'w', encoding='utf-8').write(s)
print(out)
