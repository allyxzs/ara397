#!/bin/sh
# Testes de integração do ARA 397.
set -eu
cd "$(dirname "$0")/.."
falhas=0
total=0
conferir() {
    total=$((total + 1))
    if [ "$1" = "$2" ]; then
        :
    else
        falhas=$((falhas + 1))
        echo "FALHOU: $3 (esperado [$2], obtido [$1])"
    fi
}
contem() {
    total=$((total + 1))
    case "$1" in
        *"$2"*) : ;;
        *) falhas=$((falhas + 1)); echo "FALHOU: $3 não contém [$2]" ;;
    esac
}
TMPTESTE=$(mktemp -d "${TMPDIR:-/tmp}/ara397-testes.XXXXXX" 2>/dev/null) || TMPTESTE=""
if [ -z "$TMPTESTE" ] || ! (head -c 65536 /dev/zero > "$TMPTESTE/.teste") 2>/dev/null; then
    [ -n "$TMPTESTE" ] && rm -rf "$TMPTESTE"
    TMPTESTE=$(mktemp -d "./.ara397-tmp-testes.XXXXXX")
fi
rm -f "$TMPTESTE/.teste"
trap 'rm -rf "$TMPTESTE"' EXIT INT TERM

conferir "$(./bin/ara397 --version)" "ARA 397 1.0.0" "versão"
demo=$(./bin/ara397 demo)
contem "$demo" "corda 3.464102" "demo corda"
contem "$demo" "Crofton 10.000008" "demo crofton retângulo"
contem "$demo" "6361 cruzamentos" "demo buffon"
contem "$demo" "s_A=0.565685" "demo sinograma"
contem "$demo" "centro A: 0.991613" "demo fbp"
contem "$demo" "Pico na grade (passo 0.08): 0.944800 em (0.64,0.24)" "demo pico"
contem "$(./bin/ara397 radon 1.5)" "corda R=2.645751" "radon s"
contem "$(./bin/ara397 crofton)" "Elipse a=3,b=2:  Crofton 15.865440" "crofton"
contem "$(./bin/ara397 sinograma)" "massa total" "sinograma"
contem "$(./bin/ara397 tomografia)" "centro B: 0.697097" "tomografia"
contem "$(./bin/ara397 buffon 20000)" "pi estimado 3.144160" "buffon"
contem "$(./bin/ara397 api resumo)" '"linguagem":"Icon"' "api resumo"
contem "$(./bin/ara397 api radon)" '"corda_s1":3.464102' "api radon"
contem "$(./bin/ara397 api crofton)" '"triangulo_lado2":6.000005' "api crofton"
contem "$(./bin/ara397 api sinograma)" '"s_b_45":-0.636396' "api sinograma"
contem "$(./bin/ara397 api tomografia)" '"fbp_a":0.991613' "api tomografia"
contem "$(./bin/ara397 api buffon 20000)" '"acertos":6361' "api buffon"
contem "$(./bin/ara397 pagina)" "NEGATOSCÓPIO" "página"
contem "$(./bin/ara397 ajuda)" "grafico" "ajuda"

# grafico.svg gerado pelo núcleo deve ser byte-idêntico ao versionado
./bin/ara397 grafico > "$TMPTESTE/grafico.svg"
total=$((total + 1))
if ! cmp -s "$TMPTESTE/grafico.svg" assets/grafico.svg; then
    falhas=$((falhas + 1)); echo "FALHOU: grafico.svg difere do gerado"
fi

# testes internos em Icon (77 verificações)
./bin/ara397 testes > "$TMPTESTE/testes.txt"
contem "$(cat "$TMPTESTE/testes.txt")" "77/77" "testes Icon"

echo "Integração: $((total - falhas))/$total passaram"
[ "$falhas" -eq 0 ]
