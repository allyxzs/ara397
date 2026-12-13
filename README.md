# ARA 397 — Geometria integral em Icon

![logo](assets/logo.svg)

**Ver por dentro, reta a reta**

![demo](assets/demo.gif)

Uma chapa radiográfica presa no negatoscópio: filme preto, ossos
em branco. Por trás da imagem, a matemática que a produziu — a
transformada de Radon integra sobre retas, a fórmula de Crofton
conta perímetros com retas, o sinograma guarda cada ponto como uma
senoide e a retroprojeção filtrada reconstrói o interior. Todo o
núcleo matemático é escrito em **Icon**, a linguagem de
avaliação orientada a objetivos de Griswold — aqui, cada reta
procura o seu objetivo e vota na imagem.

![print](assets/print.png)

![gráfico](assets/grafico.svg)

## Perguntas e respostas

| Pergunta | Resposta |
|---|---|
| Corda do disco de raio 2 a distância s=1 do centro? | 2·√(4−1) = **3,464102** |
| E em s=0, s=1,5 e s=2,5? | **4,000000**, **2,645751** e **0** (a reta erra o disco) |
| Integral de R(θ,s) em s (a massa)? | a área: Simpson dá **12,565721** contra π·4 = 12,566371 |
| Disco de raio 1 em (1,0): onde projeta o centro? | s₀ = cos θ: **1**, **0,5** e **0** em 0°, 60° e 90° |
| Perímetro do retângulo 3×2 por Crofton? | **10,000008** (exato 10) |
| E da elipse a=3, b=2? | **15,865440** (Ramanujan: 15,865438) |
| E do triângulo equilátero de lado 2? | **6,000005** (exato 6) |
| Agulha de Buffon l=1, pauta d=2: P(cruzar)? | 1/π = **0,318310**; em 20.000 agulhas, **6.361** cruzamentos e π ≈ **3,144160** |
| Sinograma: s de A(0,60; 0,20) e B(−0,55; −0,35) a 45°? | **0,565685** e **−0,636396** |
| Retroprojeção simples nos centros A e B? | **0,521293** e **0,490025** (borrada, fundo 0,257254 na origem) |
| E a filtrada (Ram-Lak), amplitudes verdadeiras 1,0 e 0,7? | **0,991613** e **0,697097**, fundo **0,025447** |
| Pico da reconstrução na grade de passo 0,08? | **0,944800** em **(0,64; 0,24)**, junto do ponto A |

## Como rodar

Requer o Icon (`icont`/`iconx`; no Ubuntu, pacotes `icont` e
`iconx`). O lançador procura, nesta ordem: `$ICONT_BIN`,
`~/icon-ara397/root/usr/bin/icont` (.debs extraídos, sem instalação
global) e `icont` no PATH. Ele compila o núcleo num diretório
temporário a cada invocação e não grava nada na árvore do projeto.

```sh
chmod +x bin/ara397
./bin/ara397 --version
./bin/ara397 demo
./bin/ara397 radon 1.5
./bin/ara397 buffon 20000
make test
make serve   # http://127.0.0.1:3970
```

Saída real de `./bin/ara397 tomografia`:

```text
CHAPA 4 — Tomografia: retroprojeção filtrada (Ram-Lak)
120 ângulos, s em [-2,2] passo 0.04, núcleo Ram-Lak discreto.
Retroprojeção simples (sem filtro, borrada ~1/r):
  centro A(0.60,0.20): 0.521293  centro B(-0.55,-0.35): 0.490025  origem: 0.257254
Retroprojeção filtrada (amplitudes verdadeiras 1.0 e 0.7):
  centro A: 0.991613  centro B: 0.697097
  origem (fundo): 0.025447  longe (1.20,0.80): -0.000034
Pico na grade (passo 0.08): 0.944800 em (0.64,0.24), junto do ponto A(0.60,0.20).
O filtro rampa desfaz o borrão: é assim que a tomografia vê.
```

Saída real de `./bin/ara397 buffon 20000`:

```text
Buffon: 20000 agulhas, 6361 cruzamentos, frequência 0.318050 (teórico 0.318310), pi estimado 3.144160
```

## Comandos

| Comando | O que faz |
|---|---|
| `--version` | `ARA 397 1.0.0` |
| `demo` | demonstração determinística completa (47 linhas) |
| `radon [s]` | cordas do disco; com `s` (−3 a 3), a corda naquele s |
| `crofton` | perímetros por Crofton e agulha de Buffon |
| `sinograma` | senoides dos dois pontos do fantasma |
| `tomografia` | retroprojeção simples e filtrada (Ram-Lak) |
| `buffon [n]` | simulação de Buffon com n agulhas (100 a 200.000) |
| `grafico` | SVG do perfil de Radon e do sinograma (stdout) |
| `pagina` | página HTML da chapa (stdout) |
| `api <rota> [n]` | JSON: `resumo`, `radon`, `crofton`, `sinograma`, `tomografia`, `buffon` |
| `testes` | 77 verificações internas em Icon |
| `ajuda` | ajuda |

## Web e API

`make serve` sobe um despachante Python mínimo em **127.0.0.1:3970**
(o núcleo é todo Icon; o despachante só repassa rotas, porque o
Icon de linha de comando não expõe um servidor HTTP simples). A
página é a chapa no negatoscópio: filme preto chapado, coluna e
costelas em branco, rótulo da chapa — sem gradiente, sem vidro,
sem brilho.

- `GET /` — página da chapa
- `GET /api/resumo`, `/api/radon`, `/api/crofton`, `/api/sinograma`,
  `/api/tomografia` — JSON
- `GET /api/buffon?n=20000` — JSON com simulação (`n` de 100 a
  200.000; fora disso, 400)
- rota desconhecida: 404; método diferente de GET: 405

Exemplo real de `GET /api/tomografia`:

```json
{"simples_a":0.521293,"simples_b":0.490025,"fbp_a":0.991613,"fbp_b":0.697097,"fbp_origem":0.025447,"pico":0.944800,"pico_x":0.64,"pico_y":0.24}
```

## A matemática, chapa a chapa

**Chapa 1 — Radon.** A transformada de Radon de f integra f sobre
cada reta: R(θ,s) é a integral sobre a reta de normal
(cos θ, sen θ) a distância s da origem. Para o disco de raio 2 a
integral é o comprimento da corda, 2√(4−s²), igual em todo θ.
Integrando em s recupera-se a massa (a área π·4; Simpson com 400
subintervalos dá 12,565721 — o erro vem das pontas, onde a corda
tem derivada infinita). O momento ∫s·R ds do disco deslocado dá
área × s do centro = π.

**Chapa 2 — Crofton.** Contar interseções de retas mede
comprimento: para uma curva convexa, P = ¼∫n(θ,p) dp dθ, que se
reduz a P = ∫₀^π largura(θ) dθ. O código integra a largura por
pontos médios (720 ângulos): círculo de raio 2 → 12,566371,
retângulo 3×2 → 10,000008, elipse a=3, b=2 → 15,865440 (Ramanujan
confere com 15,865438) e triângulo equilátero de lado 2 →
6,000005. A agulha de Buffon é o caso probabilístico: l=1, pauta
d=2, P(cruzar) = 2l/(πd) = 1/π; a simulação determinística (LCG
próprio, semente 397, 20.000 agulhas) cruza 6.361 vezes e estima
π ≈ 3,144160.

**Chapa 3 — Sinograma.** Um ponto (x,y) só aparece nas retas com
s = x·cos θ + y·sen θ: no plano (θ,s) ele desenha uma senoide. O
fantasma são duas gaussianas (A=1, σ=0,18 em (0,60; 0,20) e
A=0,7, σ=0,25 em (−0,55; −0,35)); a projeção de uma gaussiana
isotrópica é outra gaussiana em s, com amplitude A√(2π)σ, e a
massa total ∫R ds = ΣA·2πσ² = 0,478465 é a mesma em todo θ.

**Chapa 4 — Tomografia.** Somar as projeções de volta
(retroprojeção simples) borra a imagem com um núcleo ~1/r: os
centros valem 0,521293 e 0,490025 e a origem ainda tem 0,257254
de fundo. Filtrar cada projeção com a rampa |ω| antes de somar —
aqui, o núcleo Ram-Lak discreto h(0)=1/(4Δs²),
h(k)=−1/(π²k²Δs²) para k ímpar, 0 para k par, com 120 ângulos e
Δs=0,04 — desfaz o borrão: 0,991613 e 0,697097 nos centros
(amplitudes verdadeiras 1,0 e 0,7), fundo de 0,025447 na origem e
pico de grade 0,944800 em (0,64; 0,24). É a retroprojeção
filtrada, o algoritmo clássico da tomografia computadorizada, em
versão didática.

## Testes

```sh
make test
```

77 verificações internas em Icon (âncoras analíticas conferidas
independentemente em Python: cordas do disco, Crofton dos quatro
convexos, Buffon com semente fixa, senoides do sinograma, FBP
recuperando o pico, gráfico/página/API) e testes de integração em
shell, incluindo o `grafico.svg` byte-idêntico ao gerado pelo
núcleo.

## Estrutura

```text
bin/ara397            lançador (localiza o icont, compila e executa)
src/ara397.icn        núcleo completo em Icon
src/web.py            despachante web mínimo (127.0.0.1:3970)
tests/testes.sh       integração
tools/make_gifs.py    gera demo.gif e print.png da demo real
assets/               logo.svg, grafico.svg, demo.gif, print.png
```

## Ressalvas honestas

- A retroprojeção filtrada é didática: fantasma gaussiano com
  projeções analíticas (sem ruído, sem feixe cônico, sem
  endurecimento de feixe), 120 ângulos e interpolação linear em s.
  Tomógrafos reais lidam com contagem de fótons e calibração.
- O filtro Ram-Lak puro amplifica ruído de alta frequência; na
  prática usa-se uma rampa apodizada (Shepp-Logan, Hann). Aqui não
  há ruído, então a rampa pura é a escolha honesta.
- Simpson na massa do disco erra na sexta casa (12,565721 contra
  12,566371) porque a corda tem derivada infinita nas pontas
  s=±2; é o comportamento esperado, não um defeito escondido.
- Crofton por pontos médios com 720 ângulos: o retângulo e o
  triângulo têm largura com quinas, e o erro de ~5–8×10⁻⁶ é o
  preço da regra simples.
- Cada invocação recompila o fonte Icon com o `icont`; a
  preparação da FBP (120 ângulos × 101 amostras) é o custo
  dominante dos comandos `tomografia`/`demo`/`pagina`.
- O despachante web é Python porque o Icon de linha de comando
  não expõe HTTP simples; toda a matemática continua no núcleo
  Icon, e o despachante só repassa rotas em 127.0.0.1:3970.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).
