"""Gera ../index.html, favicon.svg, logo.svg, robots.txt e sitemap.xml a partir de index.src.html.
Uso: python3 assets-src/build.py   (rodar dentro de <projeto>/site)
O _ferramentas/publicar.py troca SITE sozinho pelo domínio real da Vercel."""
import json, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent; SITE_DIR = HERE.parent
sys.path.insert(0, str(HERE))
from logo import simbolo, logo  # noqa: E402

SITE = "https://autoescolaanchietamaua.vercel.app/"
OG_VER = 1
PREVIEW = True   # noindex enquanto for prévia

LAR, MAR, AMA, ASF, VER = "#F5620A", "#003B6E", "#FFC300", "#1C1F24", "#D7141E"
MARCA = simbolo()


def ic(corpo, vb="0 0 24 24", extra=""):
    return f'<svg viewBox="{vb}" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"{extra}>{corpo}</svg>'


def opi(corpo):  # ícone das opções do diagnóstico (marinho)
    return f'<svg viewBox="0 0 34 34" fill="none" stroke="{MAR}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{corpo}</svg>'


def placa_azul(corpo):
    return (f'<svg class="sg" viewBox="0 0 70 70" aria-hidden="true"><rect x="2" y="2" width="66" height="66" rx="10" fill="{MAR}"/>'
            f'<rect x="6" y="6" width="58" height="58" rx="7" fill="none" stroke="#fff" stroke-width="2.5"/>{corpo}</svg>')


def placa_reg(txt, tam=24):
    return (f'<svg class="sg" viewBox="0 0 70 70" aria-hidden="true"><circle cx="35" cy="35" r="33" fill="#C8102E"/><circle cx="35" cy="35" r="25" fill="#fff"/>'
            f'<text x="35" y="{35 + tam * .36:.1f}" text-anchor="middle" font-family="Overpass,sans-serif" font-weight="800" font-size="{tam}" fill="{ASF}">{txt}</text></svg>')


def placa_adv(corpo):
    return (f'<svg class="sg" viewBox="0 0 70 70" aria-hidden="true"><rect x="12" y="12" width="46" height="46" rx="5" transform="rotate(45 35 35)" fill="{AMA}" stroke="{ASF}" stroke-width="3"/>{corpo}</svg>')


# carro visto de cima, centrado em (0,0), frente para +x
def carro_topo(cor=VER, faixa=AMA, esc=1.0):
    s = esc
    return (f'<g transform="scale({s})"><rect x="-30" y="-17" width="60" height="34" rx="9" fill="{cor}"/>'
            f'<rect x="-30" y="-4" width="60" height="8" fill="{faixa}"/>'
            f'<rect x="6" y="-13" width="12" height="26" rx="3" fill="#20242A"/><rect x="-22" y="-12" width="9" height="24" rx="3" fill="#20242A"/>'
            f'<rect x="-27" y="-19" width="10" height="4" rx="1.5" fill="#111"/><rect x="16" y="-19" width="10" height="4" rx="1.5" fill="#111"/>'
            f'<rect x="-27" y="15" width="10" height="4" rx="1.5" fill="#111"/><rect x="16" y="15" width="10" height="4" rx="1.5" fill="#111"/>'
            f'<rect x="27" y="-13" width="3" height="6" rx="1" fill="#FFF3B0"/><rect x="27" y="7" width="3" height="6" rx="1" fill="#FFF3B0"/></g>')


CARRO_LADO = ('<svg class="carro" viewBox="0 0 120 50" aria-hidden="true">'
              '<path d="M8 36 L10 24 Q12 20 18 19 L34 17 L46 7 Q50 4 56 4 L80 4 Q86 4 90 9 L98 18 L110 21 Q116 23 116 29 L116 36 Z" fill="#D7141E"/>'
              '<path d="M10 25 L116 25 L116 31 L9 31 Z" fill="#FFC300"/>'
              '<path d="M50 9 Q52 7 56 7 L66 7 L66 17 L41 17 Z" fill="#20242A"/><path d="M70 7 L80 7 Q84 7 87 11 L92 17 L70 17 Z" fill="#20242A"/>'
              '<text x="62" y="30.3" text-anchor="middle" font-family="Saira Extra Condensed,sans-serif" font-weight="800" font-size="7" fill="#1C1F24" letter-spacing=".5">AUTO ESCOLA</text>'
              '<circle cx="30" cy="37" r="9" fill="#111"/><circle cx="30" cy="37" r="4" fill="#9AA0A8"/>'
              '<circle cx="94" cy="37" r="9" fill="#111"/><circle cx="94" cy="37" r="4" fill="#9AA0A8"/></svg>')

ESTRELA = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2l3 6.6 7.2.8-5.4 4.9 1.5 7.1L12 17.8 5.7 21.4l1.5-7.1L1.8 9.4 9 8.6z"/></svg>'

I = {
 "SIMBOLO": MARCA,
 "LOGO_BRANCO": logo(laranja=LAR, marinho="#FFFFFF", letras="#FFFFFF", aria=False),
 "CARRO": CARRO_LADO,
 "CARRO_TOPO": carro_topo(esc=.9),
 "CARRO_INTRO": CARRO_LADO.replace('class="carro"', 'class="in-car"'),
 "CARRO_PROG": CARRO_LADO.replace('class="carro"', 'class=""'),
 "WA": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15L2 22l5.2-1.4A10 10 0 1 0 12 2zm5.2 14c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.5-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.8s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.2.1.3 0 .5l-.4.6c-.1.1-.3.3-.1.6.7 1.1 1.5 1.8 2.6 2.4.3.1.5.1.6-.1l.8-1c.2-.2.4-.2.6-.1l1.9.9c.3.1.4.2.5.3.1.3.1.8-.1 1.4z"/></svg>',
 "IG": ic('<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r=".6" fill="currentColor"/>'),
 "PIN": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>',
 "TEL": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg>',
 "VOLANTE": ic('<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="2.5"/><path d="M3.5 10.5 9.6 12M20.5 10.5 14.4 12M12 14.5V21"/>', extra=' stroke-width="2.2"'),
 "SETA_E": ic('<path d="M15 5l-7 7 7 7"/>', extra=' stroke-width="2.4"'),
 "SETA_D": ic('<path d="M9 5l7 7-7 7"/>', extra=' stroke-width="2.4"'),
 "SETA_PLACA": '<svg viewBox="0 0 46 46" aria-hidden="true"><path d="M8 23h26M24 11l12 12-12 12" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>',
 "ASPAS": f'<svg class="aspas" viewBox="0 0 40 30" aria-hidden="true"><path d="M0 30V17Q0 4 14 0l2 5q-7 3-7 10h7v15zm22 0V17q0-13 14-17l2 5q-7 3-7 10h7v15z" fill="{LAR}"/></svg>',
 "ESTRELAS": ESTRELA * 5,
 # placas da seção CNH 2026
 "SG_APP": placa_azul('<rect x="25" y="17" width="20" height="36" rx="4" fill="none" stroke="#fff" stroke-width="3"/><path d="M31 47h8" stroke="#fff" stroke-width="3" stroke-linecap="round"/><path d="M30 28l4 4 7-8" fill="none" stroke="#FFC300" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'),
 "SG_2H": placa_reg("2h", 23),
 "SG_10": placa_adv(f'<text x="35" y="44" text-anchor="middle" font-family="Overpass,sans-serif" font-weight="800" font-size="25" fill="{ASF}">10</text>'),
 "SG_CARRO": placa_azul('<path d="M17 42l3-10q1-3 4-3h22q3 0 4 3l3 10v7h-6v-3H23v3h-6z" fill="#fff"/><circle cx="24" cy="40" r="2.6" fill="#003B6E"/><circle cx="46" cy="40" r="2.6" fill="#003B6E"/>'),
 "SG_TOX": placa_adv(f'<path d="M30 22h10M32 22v9l-7 13q-1 3 2 3h16q3 0 2-3l-7-13v-9" fill="none" stroke="{ASF}" stroke-width="3" stroke-linejoin="round"/>'),
 "SG_ADD": placa_azul('<path d="M35 20v30M20 35h30" stroke="#fff" stroke-width="5" stroke-linecap="round"/>'),
 # ícones das opções
 "I_CARRO": opi('<path d="M5 22l2.5-7q1-2.5 3.5-2.5h12q2.5 0 3.5 2.5L29 22v5h-3.5v-2.5h-17V27H5z"/><circle cx="10.5" cy="21" r="1.2" fill="#003B6E"/><circle cx="23.5" cy="21" r="1.2" fill="#003B6E"/>'),
 "I_MOTO": opi('<circle cx="8" cy="23" r="5"/><circle cx="26" cy="23" r="5"/><path d="M8 23l6-9h6l6 9M14 14l-2-4h-3M20 14l2-4h3"/>'),
 "I_AB": opi('<circle cx="9" cy="25" r="3.5"/><circle cx="21" cy="25" r="3.5"/><path d="M9 25l4-6h4l4 6"/><path d="M16 12l1.5-4q.7-1.5 2.3-1.5h6.4q1.6 0 2.3 1.5l1.5 4v3.5H16z"/>'),
 "I_CHAVE": opi('<circle cx="11" cy="17" r="6"/><circle cx="11" cy="17" r="2"/><path d="M17 17h12M25 17v4M29 17v3"/>'),
 "I_MANUAL": opi('<circle cx="9" cy="9" r="2.5"/><circle cx="17" cy="9" r="2.5"/><circle cx="25" cy="9" r="2.5"/><circle cx="9" cy="25" r="2.5"/><circle cx="17" cy="25" r="2.5"/><path d="M9 11.5v11M17 11.5v11M25 11.5V17H9"/>'),
 "I_AUTO": opi('<rect x="10" y="5" width="14" height="24" rx="4"/><path d="M15 11h4M15 17h4M15 23h4"/>'),
 "I_DUVIDA": opi('<circle cx="17" cy="17" r="12"/><path d="M13 13.5q0-4 4-4t4 3.5q0 2.5-3 3.5-1 .5-1 2v1"/><circle cx="17" cy="23.5" r=".8" fill="#003B6E"/>'),
 "I_ESCOLA": opi('<path d="M5 22l2.5-7q1-2.5 3.5-2.5h12q2.5 0 3.5 2.5L29 22v5h-3.5v-2.5h-17V27H5z"/><path d="M6 19h22" stroke="#FFC300" stroke-width="3"/>'),
 "I_PIN": opi('<path d="M17 30s9-9 9-16a9 9 0 0 0-18 0c0 7 9 16 9 16z"/><circle cx="17" cy="14" r="3"/>'),
 "I_SOL": opi('<circle cx="17" cy="17" r="5"/><path d="M17 5v3M17 26v3M5 17h3M26 17h3M8.5 8.5l2 2M23.5 23.5l2 2M8.5 25.5l2-2M23.5 10.5l2-2"/>'),
 "I_TARDE": opi('<path d="M6 24h22M10 24a7 7 0 0 1 14 0M17 9v4M8 14l2.5 2.5M26 14l-2.5 2.5"/>'),
 "I_CAL": opi('<rect x="5" y="8" width="24" height="21" rx="3"/><path d="M5 14h24M11 5v5M23 5v5"/><path d="M19 19h5v5h-5z" fill="#FFC300"/>'),
 "I_RELOGIO": opi('<circle cx="17" cy="17" r="12"/><path d="M17 10v7l5 3"/>'),
 "I_PCD": f'<svg viewBox="0 0 44 44" aria-hidden="true"><rect width="44" height="44" rx="6" fill="{MAR}"/><g fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><circle cx="21" cy="9.5" r="2.6" fill="#fff" stroke="none"/><path d="M20 14v11h10l3 8"/><path d="M20 19h8"/><path d="M16 20a9 9 0 1 0 12 11"/></g></svg>',
}

# ---------- cenas do simulador (vista de cima, 640x320) ----------
ASFALTO, CALC, LINHA = "#4A5059", "#7D848E", "#FFFFFF"


def cena(*partes, fundo="#3A3F47"):
    return f'<svg viewBox="0 0 640 320" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><rect width="640" height="320" fill="{fundo}"/>{"".join(partes)}</svg>'


def car(x, y, rot=0, cor=VER, faixa=AMA, esc=1.25):
    return f'<g transform="translate({x} {y}) rotate({rot})">{carro_topo(cor, faixa, esc)}</g>'


def rua_h(y=110, h=110):
    return (f'<rect x="0" y="{y}" width="640" height="{h}" fill="{ASFALTO}"/>'
            f'<path d="M0 {y + h / 2}H640" stroke="{AMA}" stroke-width="4" stroke-dasharray="30 22"/>')


def rua_v(x=380, w=110):
    return f'<rect x="{x}" y="0" width="{w}" height="320" fill="{ASFALTO}"/>'


def zebra(x, y, w, h, n=7, vertical=True):
    if vertical:
        passo = h / (n * 2 - 1)
        return "".join(f'<rect x="{x}" y="{y + i * 2 * passo:.1f}" width="{w}" height="{passo:.1f}" fill="#fff"/>' for i in range(n))
    passo = w / (n * 2 - 1)
    return "".join(f'<rect x="{x + i * 2 * passo:.1f}" y="{y}" width="{passo:.1f}" height="{h}" fill="#fff"/>' for i in range(n))


def pessoa(x, y, cor="#2A6FDB"):
    return (f'<g transform="translate({x} {y})"><ellipse cx="0" cy="0" rx="15" ry="10" fill="{cor}"/>'
            f'<circle cx="0" cy="0" r="7" fill="#6B4A32"/><rect x="-18" y="-4" width="6" height="8" rx="3" fill="{cor}"/><rect x="12" y="-4" width="6" height="8" rx="3" fill="{cor}"/></g>')


def pare(x, y, r=30):
    import math
    pts = " ".join(f"{x + r * math.cos(math.radians(22.5 + 45 * i)):.1f},{y + r * math.sin(math.radians(22.5 + 45 * i)):.1f}" for i in range(8))
    return (f'<rect x="{x - 3}" y="{y + r - 4}" width="6" height="40" fill="#9AA0A8"/><polygon points="{pts}" fill="#C8102E" stroke="#fff" stroke-width="4"/>'
            f'<text x="{x}" y="{y + 7}" text-anchor="middle" font-family="Overpass,sans-serif" font-weight="800" font-size="{r * .62:.0f}" fill="#fff">PARE</text>')


def semaforo(x, y, aceso="g"):
    cores = {"r": "#E2401C", "y": "#FFC300", "g": "#2BD07A"}
    luz = "".join(f'<circle cx="{x}" cy="{y + 14 + i * 24}" r="9" fill="{cores[c] if c == aceso else "#2A2E35"}"/>' for i, c in enumerate("ryg"))
    return f'<rect x="{x - 15}" y="{y}" width="30" height="76" rx="7" fill="#15181C"/>{luz}'


def seta_curva(d, cor=AMA):
    return f'<path d="{d}" fill="none" stroke="{cor}" stroke-width="8" stroke-linecap="round" stroke-dasharray="2 16"/>'


def bike(x, y):
    return (f'<g transform="translate({x} {y})"><rect x="-22" y="-2" width="44" height="4" rx="2" fill="#15181C"/>'
            f'<rect x="-24" y="-5" width="10" height="10" rx="3" fill="#15181C"/><rect x="14" y="-5" width="10" height="10" rx="3" fill="#15181C"/>'
            f'<ellipse cx="-2" cy="0" rx="10" ry="12" fill="#2BB673"/><circle cx="-2" cy="0" r="6" fill="#6B4A32"/></g>')


def medida(x1, y1, x2, y2, txt, tx, ty):
    return (f'<path d="M{x1} {y1}L{x2} {y2}" stroke="#fff" stroke-width="3" stroke-dasharray="6 6"/>'
            f'<rect x="{tx - 44}" y="{ty - 20}" width="88" height="30" rx="8" fill="#15181C"/>'
            f'<text x="{tx}" y="{ty + 1}" text-anchor="middle" font-family="Overpass Mono,monospace" font-weight="700" font-size="17" fill="#FFC300">{txt}</text>')


CENAS = [
 {"curto": "Placa PARE", "svg": cena(rua_h(), rua_v(), f'<rect x="372" y="110" width="6" height="110" fill="#fff"/>', pare(338, 62), car(250, 192)),
  "q": "Cruzamento com placa PARE. A rua parece vazia. O que você faz?",
  "ops": [["Paro totalmente antes da linha, olho para os dois lados e sigo", 0, "Na placa PARE, as rodas precisam parar de verdade."],
          ["Diminuo bem e passo devagar, sem parar de vez", 6, "Avançar a parada obrigatória é gravíssima."],
          ["Passo direto, já que não vem ninguém", 6, "Avançar a parada obrigatória é gravíssima."]],
  "exp": "CTB, art. 208: avançar o sinal vermelho ou a parada obrigatória é infração gravíssima. Na prova, o examinador observa se o carro parou mesmo."},
 {"curto": "Pedestre na faixa", "svg": cena(rua_h(), zebra(360, 116, 70, 98), pessoa(395, 150), car(200, 192)),
  "q": "Um pedestre já começou a atravessar na faixa, num trecho sem semáforo. E agora?",
  "ops": [["Paro antes da faixa e espero ele terminar de atravessar", 0, "A preferência é de quem está na faixa."],
          ["Passo antes, ele ainda está do outro lado da rua", 6, "Pedestre na faixa tem preferência, mesmo do outro lado."],
          ["Desvio por trás dele, bem devagar", 6, "Desviar não tira a obrigação de dar a preferência."]],
  "exp": "CTB, art. 214: deixar de dar preferência ao pedestre que está na faixa é gravíssima. Toda prova em SP passa por ao menos uma faixa de pedestres."},
 {"curto": "Seta", "svg": cena(rua_h(150, 110), rua_v(430, 100), car(250, 232), seta_curva("M300 232 Q440 232 455 300"), '<circle cx="290" cy="245" r="9" fill="#FFB000"/><circle cx="290" cy="245" r="16" fill="none" stroke="#FFB000" stroke-width="3" opacity=".6"/>'),
  "q": "Você vai virar à direita na próxima rua. Quando liga a seta?",
  "ops": [["Com antecedência, antes de começar a manobra", 0, "Seta é aviso: vem antes da manobra."],
          ["Na hora em que começo a virar o volante", 4, "Na hora da curva já é tarde para avisar."],
          ["Não ligo: a rua está vazia", 4, "Mesmo com a rua vazia, a seta é obrigatória."]],
  "exp": "CTB, art. 196: deixar de indicar com antecedência a mudança de direção é grave."},
 {"curto": "Cinto", "svg": cena(f'<rect x="210" y="40" width="220" height="240" rx="40" fill="#2A2E35"/><rect x="250" y="70" width="140" height="190" rx="30" fill="#4A5059"/><circle cx="320" cy="62" r="34" fill="#4A5059"/><path d="M262 92 L380 236" stroke="{AMA}" stroke-width="16" stroke-linecap="round"/><path d="M262 230 L380 230" stroke="{AMA}" stroke-width="16" stroke-linecap="round"/><rect x="368" y="220" width="30" height="22" rx="5" fill="#9AA0A8"/>'),
  "q": "Você entrou no carro para a prova. Qual a ordem certa?",
  "ops": [["Ajusto banco e espelhos, coloco o cinto e só então dou a partida", 0, "Cinto antes de o carro andar."],
          ["Saio da vaga e coloco o cinto no primeiro semáforo", 4, "Andar sem cinto, nem que seja um metro, já conta."]],
  "exp": "CTB, art. 167: dirigir sem o cinto de segurança é grave. Banco e espelhos se ajustam antes de sair, com o carro parado."},
 {"curto": "Ciclista", "svg": cena(rua_h(), '<rect x="0" y="212" width="640" height="8" fill="#9AA0A8"/>', bike(430, 196), car(300, 152), medida(430, 160, 430, 184, "1,5 m", 500, 160)),
  "q": "Tem um ciclista à sua frente, no canto direito da faixa. Como você passa?",
  "ops": [["Espero o momento certo e passo a pelo menos 1,5 m dele", 0, "Distância de 1,5 m, sem pressa."],
          ["Passo rente, ele está devagar mesmo", 2, "Passar colado na bicicleta é infração e é perigoso."]],
  "exp": "CTB, art. 201: deixar de guardar 1,5 m ao passar ou ultrapassar bicicleta é média. O percurso da prova em SP pode ter ciclistas."},
 {"curto": "Buzina", "svg": cena(rua_h(), car(330, 192, 0, "#8A919B", "#8A919B"), car(200, 192), semaforo(470, 20, "g"), f'<path d="M140 147 q-14 45 0 90M118 135 q-22 57 0 114" fill="none" stroke="{AMA}" stroke-width="5" stroke-linecap="round" opacity=".8"/>'),
  "q": "O sinal abriu e o carro da frente não saiu. O que você faz?",
  "ops": [["Espero alguns segundos e, se precisar, dou um toque breve", 0, "Toque breve de advertência é permitido."],
          ["Buzino longo, várias vezes", 1, "Buzina prolongada é infração."]],
  "exp": "CTB, art. 227: usar a buzina fora do toque breve de advertência é leve. É pouco ponto, mas soma."},
 {"curto": "Parar na faixa", "svg": cena(rua_h(), zebra(400, 116, 64, 98), car(330, 192, 0, "#8A919B", "#8A919B"), car(200, 192), semaforo(520, 18, "y")),
  "q": "O trânsito está parado logo depois da faixa de pedestres e o semáforo vai mudar. Você avança?",
  "ops": [["Paro antes da faixa e espero o próximo verde", 0, "A faixa fica livre para quem atravessa."],
          ["Avanço e paro em cima da faixa, para não perder o sinal", 2, "Parar em cima da faixa na mudança do sinal é infração."]],
  "exp": "CTB, art. 183: parar o veículo sobre a faixa de pedestres na mudança de sinal é média."},
 {"curto": "Estacionar", "svg": cena(f'<rect x="0" y="0" width="640" height="210" fill="{ASFALTO}"/><rect x="0" y="210" width="640" height="14" fill="#C9CED5"/><rect x="0" y="224" width="640" height="96" fill="#8A919B"/>', car(300, 170), medida(380, 190, 380, 210, "? cm", 470, 190)),
  "q": "Fim do percurso: estacione junto à calçada. Onde o carro fica?",
  "ops": [["Paralelo à calçada e a até 50 cm da guia", 0, "Esse é o estacionamento certo."],
          ["A uns 70 cm da guia, para não raspar a roda", 1, "Entre 50 cm e 1 m da guia é infração leve."],
          ["A mais de 1 metro da guia", 4, "Mais de 1 m da guia é grave."]],
  "exp": "CTB, art. 181: estacionar de 50 cm a 1 m da guia é leve; a mais de 1 m, grave. Em SP o estacionamento é avaliado no fim do percurso."},
]
I["CENAS"] = json.dumps(CENAS, ensure_ascii=False)

t = (HERE / "index.src.html").read_text(encoding="utf-8")
t = t.replace("{{SITE}}", SITE).replace("{{OG_VER}}", str(OG_VER)).replace("{{ROBOTS}}", '<meta name="robots" content="noindex">' if PREVIEW else "")
for k, v in I.items():
    t = t.replace("{{%s}}" % k, v)
assert "{{" not in t, "marcador sem valor: " + t[t.index("{{"):t.index("{{") + 30]
(SITE_DIR / "index.html").write_text(t, encoding="utf-8")
(SITE_DIR / "favicon.svg").write_text(MARCA.replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ', 1).replace(' aria-hidden="true"', ''), encoding="utf-8")
(SITE_DIR / "logo.svg").write_text(logo(aria=False).replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ', 1), encoding="utf-8")
(SITE_DIR / "robots.txt").write_text(("User-agent: *\nDisallow: /\n" if PREVIEW else "User-agent: *\nAllow: /\n") + f"Sitemap: {SITE}sitemap.xml\n", encoding="utf-8")
(SITE_DIR / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{SITE}</loc></url></urlset>\n', encoding="utf-8")
print("index.html", (SITE_DIR / "index.html").stat().st_size // 1024, "KB")
