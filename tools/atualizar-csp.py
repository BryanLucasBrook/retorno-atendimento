#!/usr/bin/env python3
"""Recalcula a política de segurança (CSP) do index.html.

Rode depois de qualquer mudança em um bloco <script> ou <style> do index.html:
    python3 tools/atualizar-csp.py
A CSP só permite os blocos cujo conteúdo bate com o hash; qualquer código
alterado sem rodar este script fica bloqueado pelo navegador.
"""
import base64, hashlib, re, pathlib, sys

arq = pathlib.Path(__file__).resolve().parent.parent / "index.html"
html = arq.read_text(encoding="utf-8")

def hashes(tag):
    blocos = re.findall(r"<%s>(.*?)</%s>" % (tag, tag), html, flags=re.S)
    return " ".join("'sha256-%s'" % base64.b64encode(hashlib.sha256(b.encode("utf-8")).digest()).decode() for b in blocos)

csp = "; ".join([
    "default-src 'none'",
    "script-src " + hashes("script"),
    "style-src " + hashes("style"),
    "font-src data:",
    "img-src 'self' data:",
    "manifest-src 'self'",
    "worker-src 'self'",
    "connect-src 'none'",
    "base-uri 'none'",
    "form-action 'none'",
    "object-src 'none'",
])
novo, n = re.subn(r'<meta http-equiv="Content-Security-Policy" content="[^"]*">',
                  '<meta http-equiv="Content-Security-Policy" content="%s">' % csp, html, count=1)
if n != 1:
    sys.exit("Meta de CSP não encontrada no index.html")
arq.write_text(novo, encoding="utf-8")
print("CSP atualizada:", csp.count("sha256"), "blocos permitidos")
