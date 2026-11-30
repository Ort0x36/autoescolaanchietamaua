# Site: Auto Escola Anchieta Mauá (prévia)

- Gerar: `python3 assets-src/build.py` (dentro de `site/`). Imagem do link: `python3 assets-src/make_og.py`.
- Logo em vetor: `assets-src/logo.py` (símbolo contornado do original, letras Oswald em curvas).
- `WHATSAPP_NUMBER` fica no `<script>` de `assets-src/index.src.html`, vazio na prévia. Quando a escola autorizar, dá para usar um número por unidade.
- Fotos: Google Maps da escola (fotos do instrutor Naldo, dez/2024 a mai/2026), com as placas dos carros borradas. Fontes em `../docs/fotos/FONTES.md`.
- A confirmar com a Janete: faixas de aulas sugeridas pelo diagnóstico, carro automático, aulas para habilitados, horário da unidade 2, telefones que são WhatsApp, preços.
- Horário ao vivo testável com `?t=HH:MM&d=0..6`.
- Abertura com o logo: aparece uma vez por visita (sessionStorage `anc-intro`) e nunca com "reduzir movimento". Balão da Anchieta: aos 22 s, a 42% da página ou na intenção de saída; some depois do diagnóstico; `?fala=1` mostra na hora para testar.
