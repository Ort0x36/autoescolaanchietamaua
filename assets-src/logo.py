"""Logo da Auto Escola Anchieta (Centro de Formação de Condutores Anchieta) em vetor.
O símbolo foi contornado a partir do logo real (docs/trace.py, docs/mark.svg). As letras são Oswald (OFL) em curvas.
Uso: from logo import simbolo, logo  ->  string <svg>."""
import re, pathlib, functools
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

F = pathlib.Path(__file__).resolve().parent / "fontes-logo"
LARANJA, MARINHO = "#F5620A", "#003B6E"
# símbolo no quadro 950 x 725 do contorno
P_LARANJA = "M517 30 L632 222 L570 272 L517 197 L372 438 C377 436 390 430 400 425 C410 420 420 414 430 409 C440 404 450 398 460 392 C470 386 480 380 490 373 C500 366 510 360 520 353 C530 346 540 340 550 333 C560 326 570 318 580 310 C590 302 600 295 610 287 C620 279 630 270 640 261 C650 252 660 244 670 235 C680 226 690 215 700 205 C710 195 720 184 730 173 C740 162 751 150 760 139 C769 128 779 115 783 110 C778 119 765 146 755 164 C745 182 735 199 725 215 C715 231 705 245 695 259 C685 273 675 287 665 299 C655 311 645 322 635 333 C625 344 615 355 605 365 C595 375 585 385 575 394 C565 403 555 412 545 420 C535 428 525 436 515 444 C505 452 495 460 485 467 C475 474 465 481 455 487 C445 493 435 499 425 505 C415 511 405 516 395 522 C385 528 375 533 365 538 C355 543 345 547 335 551 C325 555 315 560 305 564 C295 568 285 573 275 577 C265 581 255 584 245 588 C235 592 225 595 215 598 C205 601 193 605 185 607 C177 609 171 608 168 608 Z"
P_MARINHO = "M690 320 L925 698 L305 700 C311 700 329 702 340 700 C351 698 360 694 370 691 C380 688 390 684 400 681 C410 678 420 675 430 671 C440 667 450 662 460 657 C470 652 480 649 490 644 C500 639 512 633 520 629 C528 625 537 622 540 621 L775 617 L686 472 C682 475 669 484 660 492 C651 500 640 512 630 520 C620 528 610 536 600 543 C590 550 580 556 570 562 C560 568 550 574 540 580 C530 586 520 591 510 596 C500 601 490 607 480 612 C470 617 460 621 450 625 C440 629 430 634 420 638 C410 642 400 646 390 649 C380 652 370 656 360 659 C350 662 340 666 330 669 C320 672 310 673 300 675 C290 677 280 680 270 682 C260 684 250 686 240 688 C230 690 220 692 210 693 C200 694 190 694 180 695 C170 696 160 697 150 698 C140 699 130 699 120 699 C110 699 100 701 90 700 C80 699 72 695 60 695 C48 695 22 698 15 698 C19 698 31 696 40 695 C49 694 60 692 70 690 C80 688 90 685 100 683 C110 681 120 678 130 676 C140 674 150 671 160 668 C170 665 180 663 190 660 C200 657 210 653 220 650 C230 647 240 644 250 640 C260 636 270 632 280 628 C290 624 300 620 310 616 C320 612 330 607 340 603 C350 599 360 595 370 590 C380 585 390 580 400 575 C410 570 420 564 430 558 C440 552 450 546 460 540 C470 534 480 528 490 521 C500 514 510 506 520 499 C530 492 540 485 550 477 C560 469 570 460 580 451 C590 442 600 432 610 422 C620 412 630 402 640 390 C650 378 662 365 670 353 C678 341 687 326 690 320 Z"


@functools.lru_cache(None)
def fonte(peso):
    return TTFont(str(F / f"oswald-{peso}.ttf"))


def r1(s):
    return re.sub(r"-?\d+\.\d+", lambda m: ("%.1f" % float(m.group())).rstrip("0").rstrip("."), s)


def texto(peso, txt, cx, base, alt, largura=None, track=0):
    """texto centrado em cx, base na linha `base`, altura de maiúscula `alt`; `largura` força a largura total"""
    f = fonte(peso); cap = f["OS/2"].sCapHeight or 700; s = alt / cap
    gs = f.getGlyphSet(); cm = f.getBestCmap()
    ws = [gs[cm[ord(c)]].width * s for c in txt]
    nat = sum(ws) + track * (len(txt) - 1)
    sx = (largura / nat) if largura else 1
    x = cx - nat * sx / 2; d = ""
    for c, w in zip(txt, ws):
        pen = SVGPathPen(gs); gs[cm[ord(c)]].draw(TransformPen(pen, (s * sx, 0, 0, -s, x, base)))
        d += pen.getCommands(); x += (w + track) * sx
    return r1(d)


def simbolo(laranja=LARANJA, marinho=MARINHO, aria=True):
    a = ' aria-hidden="true"' if aria else ''
    return (f'<svg viewBox="0 0 950 725"{a}><path style="fill:{laranja}" d="{P_LARANJA}"/>'
            f'<path style="fill:{marinho}" d="{P_MARINHO}"/></svg>')


def logo(laranja=LARANJA, marinho=MARINHO, letras=None, aria=True, titulo="Auto Escola Anchieta"):
    """logo completo empilhado (símbolo, CENTRO DE FORMAÇÃO DE CONDUTORES, ANCHIETA). `letras` pinta a linha de cima."""
    letras = letras or marinho
    a = ' aria-hidden="true"' if aria else f' role="img" aria-label="{titulo}"'
    l1 = texto(700, "CENTRO DE FORMAÇÃO DE CONDUTORES", 530, 548, 39, largura=800)
    l2 = texto(700, "ANCHIETA", 527, 702, 136, largura=645)
    g = f'<g transform="translate(225 60) scale(.6)"><path style="fill:{laranja}" d="{P_LARANJA}"/><path style="fill:{marinho}" d="{P_MARINHO}"/></g>'
    return (f'<svg viewBox="100 60 840 660"{a}>{g}<path style="fill:{letras}" d="{l1}"/>'
            f'<path style="fill:{laranja}" d="{l2}"/></svg>')


if __name__ == "__main__":
    import sys
    out = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/tmp/logo-anchieta.svg")
    out.write_text(logo().replace("<svg ", '<svg xmlns="http://www.w3.org/2000/svg" ', 1))
    print(out)
