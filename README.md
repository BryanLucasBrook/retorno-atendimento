# WhatsSAP

Formulário para montar o retorno de atendimento: modelo para colar no SAP e mensagem pronta para o grupo do WhatsApp (envio direto ou por QR Code).

Acesse pelo navegador: https://bryanlucasbrook.github.io/retorno-atendimento/

## Segurança e privacidade

- Os dados preenchidos ficam salvos só no navegador de quem usa. Nada é enviado para servidor.
- A página não carrega nada de outros sites: a fonte (IBM Plex Sans, SIL OFL 1.1) e o gerador de QR Code (qrcode-generator 1.4.4, MIT) estão embutidos no `index.html`.
- A política de segurança (CSP) só permite os scripts e estilos do próprio arquivo e bloqueia envio de dados para fora.
- Depois de mudar qualquer bloco `<script>` ou `<style>` do `index.html`, rode `python3 tools/atualizar-csp.py`, senão o navegador bloqueia o código alterado.
- `sw.js` guarda a página para funcionar sem internet.
