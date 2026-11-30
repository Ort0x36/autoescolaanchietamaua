"""Gera ../og-image.jpg (1200x630), a prévia do link no WhatsApp. Uso: python3 assets-src/make_og.py"""
import pathlib, sys
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent; IMG = (HERE.parent / "img").as_uri()
sys.path.insert(0, str(HERE))
from logo import logo
LG = logo(laranja="#F5620A", marinho="#FFFFFF", letras="#FFFFFF")
HTML = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Overpass:wght@600;800&family=Saira+Extra+Condensed:wght@800&display=swap" rel="stylesheet">
<style>*{{margin:0;padding:0;box-sizing:border-box}} body{{width:1200px;height:630px;overflow:hidden;background:#1C1F24;font-family:Overpass;color:#fff;position:relative}}
.ft{{position:absolute;right:0;top:0;width:610px;height:560px;clip-path:polygon(14% 0,100% 0,100% 100%,0 100%);overflow:hidden}}
.ft img{{width:100%;height:100%;object-fit:cover;object-position:62% 62%}}
.lg{{position:absolute;left:56px;top:46px;width:250px}}
h1{{position:absolute;left:56px;top:262px;width:600px;font:800 92px/.92 "Saira Extra Condensed";}}
h1 em{{font-style:normal;color:#FFC300}}
.sel{{position:absolute;left:56px;top:470px;display:flex;gap:10px}}
.sel span{{background:#2A2E35;padding:10px 16px;border-radius:10px;font:800 21px/1 Overpass}}
.fx{{position:absolute;left:0;right:0;bottom:0;height:70px;background:#FFC300;border-top:5px solid #1C1F24;display:flex;align-items:center;gap:26px;padding-left:56px;font:800 32px/1 "Saira Extra Condensed";color:#1C1F24;letter-spacing:.05em}}
.fx i{{width:12px;height:12px;background:#1C1F24;transform:rotate(45deg)}}
</style></head><body>
<div class="ft"><img src="{IMG}/fachada-frota-1100.jpg"></div>
<div class="lg">{LG}</div>
<h1>Auto Escola<br>em Mauá desde <em>2003</em></h1>
<div class="sel"><span>Carro, moto e PCD</span><span>Jardim São Judas e Parque São Vicente</span></div>
<div class="fx">AUTO ESCOLA<i></i>QUANTAS AULAS EU PRECISO?<i></i>VOCÊ PASSARIA NA PROVA?</div>
</body></html>"""
tmp = HERE / "og-image.html"; tmp.write_text(HTML, encoding="utf-8")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.goto(tmp.as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
    pg.screenshot(path=str(HERE.parent / "og-image.jpg"), type="jpeg", quality=84); b.close()
tmp.unlink()
kb = (HERE.parent / "og-image.jpg").stat().st_size // 1024
print("og-image.jpg", kb, "KB", "(ATENÇÃO: acima de 300 KB)" if kb > 300 else "")
