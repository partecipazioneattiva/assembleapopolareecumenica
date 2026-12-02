#!/usr/bin/env python3
"""Web TV APE (02/12/2026): scrive _contenuti/webtv.html, la sezione video del sito APE.
Fonti: i video lunghi fissi qui sotto + le puntate di «APE spiegata a puntate» (pagine_risposta.pubblicate()).
Neutro: zero PA. Non fa commit ne' push. Chiamato da costruisci.py prima di generare le pagine."""
import html, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pagine_risposta as pr

QUI = pr.QUI
e = lambda t: html.escape(t, quote=True)
YT = 'https://www.youtube.com/@assembleapopolareecumenica'
YT_ISCRIVITI = YT + '?sub_confirmation=1'      # il parametro solo sul bottone «Iscriviti»
MAIL = 'info@assembleapopolareecumenica.it'

# (titolo, riassunto, indirizzo, copertina 16:9)
IN_EVIDENZA = [
    ('Il Progetto APE, spiegato per intero',
     'Undici minuti, con i documenti sullo schermo: il problema, le radici, le tre leggi, i costi e i punti deboli.',
     './#video-progetto', 'images/ape-progetto-spiegato-copertina.webp'),
    ('E dopo il voto? L’APE in sei minuti',
     'Cittadini sorteggiati, istituzioni obbligate a rispondere, referendum senza quorum.',
     './#video', 'images/ape-dopo-il-voto-copertina.webp'),
]

CSS = '''<style>
.wt-hero{background:linear-gradient(120deg,#0e2a40 0%,#17507a 100%);color:#fff;text-align:center;padding:40px 20px 34px}
.wt-hero img{width:128px;height:128px;border-radius:50%;background:#fff;margin:0 auto 14px;display:block}
.wt-hero h1{font-family:Merriweather,Georgia,serif;font-size:1.9em;line-height:1.3;margin:0 auto 10px;max-width:760px;color:#fff}
.wt-hero p{max-width:680px;margin:0 auto 6px;font-family:Montserrat,system-ui,sans-serif;font-size:1.05em;line-height:1.6;color:#e8f1f8}
.wt-btn{display:inline-block;background:#C8A84B;color:#14284B!important;font-family:Montserrat,system-ui,sans-serif;font-weight:800;padding:13px 24px;border-radius:50px;text-decoration:none;margin:14px 8px 0}
.wt-btn.s{background:#fff}
.wt-wrap{max-width:1040px;margin:0 auto;padding:30px 20px 10px;font-family:Merriweather,Georgia,serif;font-size:1.06em;line-height:1.8;color:#222}
.wt-wrap h2{font-family:Merriweather,Georgia,serif;font-size:1.4em;margin:30px 0 12px;color:#14284B}
.wt-spazio{background:#f2f7fb;border:2px solid #9cc3e0;border-radius:16px;padding:18px 24px;margin:6px 0 10px;font-family:Montserrat,system-ui,sans-serif;font-size:.98em;line-height:1.65}
.wt-spazio p{margin:0 0 8px}
.wt-griglia{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:18px}
.wt-card{display:block;text-decoration:none;color:#222;background:#fff;border:1px solid #cfdbe5;border-radius:14px;overflow:hidden;height:100%}
.wt-card:hover,.wt-card:focus-visible{border-color:#17507a;box-shadow:0 2px 10px rgba(20,40,75,.18)}
.wt-card img{display:block;width:100%;aspect-ratio:16/9;height:auto;background:#0e2a40}
.wt-card span{display:block;padding:10px 14px 14px;font-family:Montserrat,system-ui,sans-serif;font-size:.95em;line-height:1.45}
.wt-card b{display:block;color:#14284B;margin-bottom:4px}
.wt-ev .wt-griglia{grid-template-columns:repeat(auto-fill,minmax(300px,1fr))}
.wt-fine{text-align:center;margin:30px 0 26px}
</style>'''


def card(titolo, sotto, href, img, data=''):
    d = f'<small>{e(data)}</small> ' if data else ''
    return (f'<li><a class="wt-card" href="{e(href)}"><img src="{e(img)}" alt="" width="1600" height="900" loading="lazy">'
            f'<span><b>{e(titolo)}</b>{d}{e(sotto)}</span></a></li>')


def main():
    puntate = sorted(pr.pubblicate(), key=lambda d: -d['g'])
    righe = []
    for d in puntate:
        N = f'ape-spot-{d["g"]:02d}-{d["slug"]}'
        img = f'images/{N}-copertina.webp'
        if not os.path.exists(QUI + img):
            print('webtv: manca', img); continue
        righe.append(card(d['titolo'], f'Puntata {d["g"]} di «APE spiegata a puntate»', f'{d["slug"]}.html', img))
    ev = ''.join(card(t, r, h, i) for t, r, h, i in IN_EVIDENZA)
    corpo = f'''<!-- Web TV APE, 02/12/2026. Generata da _tools/webtv_ape.py: non si modifica a mano. -->
{CSS}
<div class="wt-hero">
  <img src="images/ape-webtv-marchio.webp" alt="Web TV APE, Assemblea Popolare Ecumenica" width="400" height="400">
  <h1>Web TV APE: uno spazio per tutti</h1>
  <p>La Web TV dell&rsquo;Assemblea Popolare Ecumenica nasce per dare spazio a tutti: cittadini, associazioni, comitati, gruppi e movimenti, con lo stesso peso. Qui trovi i video del Progetto APE; presto qui potranno raccontarsi anche altre voci.</p>
  <a class="wt-btn" href="{YT_ISCRIVITI}" target="_blank" rel="noopener noreferrer">Iscriviti al canale YouTube dell&rsquo;APE</a>
</div>
<div class="wt-wrap">
  <div class="wt-spazio">
    <p><strong>Hai una proposta o vuoi essere intervistato?</strong> La Web TV &egrave; aperta a chi vuole farsi conoscere: un&rsquo;associazione, un gruppo civico, un comitato, una persona. Nessuno &egrave; troppo piccolo, nessuno ha la precedenza.</p>
    <p>Per proposte, interviste e contributi video scrivici a <a href="mailto:{MAIL}">{MAIL}</a>, raccontando chi sei e di che cosa vuoi parlare.</p>
  </div>
  <section class="wt-ev"><h2>In evidenza</h2><ul class="wt-griglia">{ev}</ul></section>
  <section><h2>APE spiegata a puntate</h2><p>Una domanda, una risposta, un video: ogni puntata ha la sua pagina con il testo scritto.</p><ul class="wt-griglia">{''.join(righe)}</ul></section>
  <p class="wt-fine"><a class="wt-btn" href="{YT_ISCRIVITI}" target="_blank" rel="noopener noreferrer">Iscriviti al canale YouTube dell&rsquo;APE</a>
  <a class="wt-btn s" style="border:2px solid #14284B" href="rete.html#aderisci">Aderisci alla Rete APE</a></p>
  <p style="font-size:.86em;color:#4a5a66">Video con voce di sintesi e immagini generate con l&rsquo;intelligenza artificiale.</p>
</div>
'''
    open(QUI + '_contenuti/webtv.html', 'w', encoding='utf-8').write(corpo)
    print(f'webtv: {len(righe)} puntate + {len(IN_EVIDENZA)} in evidenza')


if __name__ == '__main__':
    main()
