# Makefile do ARA 397 — Geometria integral em Icon.

.PHONY: build test demo grafico serve clean

build:
	./bin/ara397 --version

test:
	sh tests/testes.sh

demo:
	./bin/ara397 demo

grafico:
	./bin/ara397 grafico > assets/grafico.svg

serve:
	python3 src/web.py 3970

clean:
	rm -rf build .ara397-tmp.*
