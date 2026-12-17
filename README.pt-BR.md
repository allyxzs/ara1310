<p align="center"><img src="assets/demo.gif" alt="Demo do ARA 1310" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="Logo do ARA 1310" width="120"></p>

# ARA 1310 — Curador de Museus

**Pendure a exposição na parede da galeria: as peças certas, em contexto, só na sua máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1310/actions/workflows/ci.yml/badge.svg)

> ARA 1310 · Curador de Museus — seleciona e contextualiza acervos de museus (família ARA 13xx)

## O que faz

O ARA 1310 seleciona e contextualiza objetos de acervos de museus para uma exposição. A partir de JSON `{slots, objects:[{title, period, theme, condition 0-100, rarity 0-100, loanable}]}` ele pontua cada peça (`0,55·raridade + 0,45·condição`), preenche as vagas de forma gulosa com bônus de diversidade (+12 para tema novo, +8 para período novo), exclui peças frágeis (condição abaixo de 40) por conservação com motivo explícito, mostra a cobertura de temas/períodos e o banco de reservas, e escreve um texto de contexto para cada peça selecionada em inglês, português e espanhol.

- Parede de galeria marfim neon com peças emolduradas como componente-herói; clique numa moldura para ler o contexto curatorial
- Gráfico de scores gerado pelo próprio código
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo determinística offline

## Interface

![ARA 1310](assets/print.png)

## Gráfico gerado pelo próprio código

![gráfico](assets/grafico.svg)

## Como rodar

Sem dependências externas. Python 3, só biblioteca padrão.

```bash
./bin/ara1310 demo
./bin/ara1310 demo --lang pt        # também: --lang es
./bin/ara1310 curate exemplo/acervo.json
./bin/ara1310 grafico assets/grafico.svg
./bin/ara1310 serve   # http://127.0.0.1:13100
make check
```

## Demo determinística

```text
ARA 1310 — Museum Curator (demo, 2026-12-17)
1. Portrait of the Archivist    portrait     19th century         score 90.2 (+20)
   Piece 1: “Portrait of the Archivist” represents the portrait theme in the 19th century period (condition 88/100, rarity 92/100), available for loan.
2. Bronze Cartographer          sculpture    early 20th century   score 89.0 (+20)
5/5 selected · themes 83.3% · periods 100.0% · excluded 1 · reserve 3
```

O estandarte de seda frágil (raridade 99, condição 28) é excluído por conservação apesar da raridade — exatamente o tipo de troca que a ferramenta torna visível.

## Exemplo de entrada

Veja [`exemplo/acervo.json`](exemplo/acervo.json) — dados fictícios e fixos (data de referência 2026-12-17), totalmente offline.

## API local

| Método | Rota | Descrição |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1310","porta":13100}` |
| GET | `/api/demo` | curadoria da demo determinística |
| POST | `/api/curate` | curadoria de `{"slots":5,"objects":[...]}` |

## Testes

```bash
make test
make check   # testes + diff byte a byte do gráfico + demo + exemplo
```

Os testes cobrem a seleção gulosa com diversidade, a exclusão por conservação, os textos de contexto trilíngues, conjuntos de chaves i18n idênticos em EN/PT/ES, o seletor de idioma com `localStorage` e os três READMEs interligados.

## Privacidade

Roda só em `127.0.0.1`, offline, sem telemetria, sem CDN e sem nuvem. Os dados do seu acervo nunca saem da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com a preferência salva em `localStorage`.

## Limites honestos

É uma ajuda transparente de pontuação sobre dados que você fornece: condição e raridade são estimativas suas, e pesos e bônus são heurísticas simples e inspecionáveis. **Não** substitui curadores, conservadores, pesquisa de proveniência, avaliação para seguro nem políticas de museu.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).
