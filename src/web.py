#!/usr/bin/env python3
"""Despachante web mínimo do ARA 397.

O núcleo matemático é todo em Icon (src/ara397.icn); este arquivo
só escuta em 127.0.0.1:3970 e repassa as rotas para o executável,
porque o Icon de linha de comando (icont/iconx) não expõe um
servidor HTTP simples sem a biblioteca gráfica.
"""
import json
import subprocess
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

RAIZ = Path(__file__).resolve().parent.parent
BIN = RAIZ / "bin" / "ara397"
ROTAS_API = {"resumo", "radon", "crofton", "sinograma", "tomografia",
             "buffon"}


def rodar(*args):
    r = subprocess.run([str(BIN), *args], capture_output=True, text=True,
                       timeout=180)
    return r.stdout


class Manipulador(BaseHTTPRequestHandler):
    def responder(self, codigo, corpo, tipo="application/json; charset=utf-8"):
        dados = corpo.encode("utf-8")
        self.send_response(codigo)
        self.send_header("Content-Type", tipo)
        self.send_header("Content-Length", str(len(dados)))
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(dados)

    def do_GET(self):
        url = urlparse(self.path)
        if url.path == "/":
            self.responder(200, rodar("pagina"), "text/html; charset=utf-8")
        elif url.path.startswith("/api/"):
            rota = url.path[len("/api/"):]
            if rota not in ROTAS_API:
                self.responder(404, json.dumps({"erro": "rota desconhecida"}))
                return
            qs = parse_qs(url.query)
            n = qs.get("n", ["20000"])[0]
            if not n.isdigit() or not (100 <= int(n) <= 200000):
                self.responder(400, json.dumps(
                    {"erro": "n deve ser inteiro entre 100 e 200000"}))
                return
            self.responder(200, rodar("api", rota, n).strip())
        else:
            self.responder(404, json.dumps({"erro": "rota desconhecida"}))

    def metodo_nao_permitido(self):
        self.responder(405, json.dumps({"erro": "método não permitido"}))

    do_POST = metodo_nao_permitido
    do_PUT = metodo_nao_permitido
    do_DELETE = metodo_nao_permitido
    do_PATCH = metodo_nao_permitido
    do_HEAD = metodo_nao_permitido
    do_OPTIONS = metodo_nao_permitido

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    porta = int(sys.argv[1]) if len(sys.argv) > 1 else 3970
    HTTPServer(("127.0.0.1", porta), Manipulador).serve_forever()
