<p align="center"><img src="assets/demo.gif" alt="Demo de ARA 1310" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="Logo de ARA 1310" width="120"></p>

# ARA 1310 — Curador de Museos

**Cuelga la exposición en la pared de la galería: las piezas correctas, en contexto, solo en tu máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1310/actions/workflows/ci.yml/badge.svg)

> ARA 1310 · Curador de Museus — seleciona e contextualiza acervos de museus (família ARA 13xx)

## Qué hace

ARA 1310 selecciona y contextualiza objetos de colecciones de museos para una exposición. Desde JSON `{slots, objects:[{title, period, theme, condition 0-100, rarity 0-100, loanable}]}` puntúa cada pieza (`0,55·rareza + 0,45·condición`), llena las plazas de forma voraz con bonos de diversidad (+12 por tema nuevo, +8 por período nuevo), excluye piezas frágiles (condición por debajo de 40) por conservación con motivo explícito, muestra la cobertura de temas/períodos y el banco de reservas, y escribe un texto de contexto para cada pieza seleccionada en inglés, portugués y español.

- Pared de galería marfil neón con piezas enmarcadas como componente héroe; haz clic en un marco para leer su contexto curatorial
- Gráfico de puntuaciones generado por el propio código
- Interfaz trilingüe EN (predeterminado) / PT / ES con preferencia guardada
- CLI + API JSON local, demo determinista sin conexión

## Interfaz

![ARA 1310](assets/print.png)

## Gráfico generado por el propio código

![gráfico](assets/grafico.svg)

## Cómo ejecutar

Sin dependencias externas. Python 3, solo biblioteca estándar.

```bash
./bin/ara1310 demo
./bin/ara1310 demo --lang pt        # también: --lang es
./bin/ara1310 curate exemplo/acervo.json
./bin/ara1310 grafico assets/grafico.svg
./bin/ara1310 serve   # http://127.0.0.1:13100
make check
```

## Demo determinista

```text
ARA 1310 — Museum Curator (demo, 2026-12-17)
1. Portrait of the Archivist    portrait     19th century         score 90.2 (+20)
   Piece 1: “Portrait of the Archivist” represents the portrait theme in the 19th century period (condition 88/100, rarity 92/100), available for loan.
2. Bronze Cartographer          sculpture    early 20th century   score 89.0 (+20)
5/5 selected · themes 83.3% · periods 100.0% · excluded 1 · reserve 3
```

El estandarte de seda frágil (rareza 99, condición 28) se excluye por conservación pese a su rareza: exactamente el tipo de compromiso que la herramienta hace visible.

## Ejemplo de entrada

Mira [`exemplo/acervo.json`](exemplo/acervo.json): datos ficticios y fijos (fecha de referencia 2026-12-17), totalmente sin conexión.

## API local

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1310","porta":13100}` |
| GET | `/api/demo` | curaduría de la demo determinista |
| POST | `/api/curate` | curaduría de `{"slots":5,"objects":[...]}` |

## Pruebas

```bash
make test
make check   # pruebas + diff byte a byte del gráfico + demo + ejemplo
```

Las pruebas cubren la selección voraz con diversidad, la exclusión por conservación, los textos de contexto trilingües, conjuntos de claves i18n idénticos en EN/PT/ES, el selector de idioma con `localStorage` y los tres README enlazados.

## Privacidad

Funciona solo en `127.0.0.1`, sin conexión, sin telemetría, sin CDN y sin nube. Los datos de tu colección nunca salen de tu máquina. La interfaz es trilingüe (EN predeterminado, PT, ES) con la preferencia guardada en `localStorage`.

## Límites honestos

Es una ayuda transparente de puntuación sobre datos que aportas: condición y rareza son estimaciones tuyas, y pesos y bonos son heurísticas simples e inspeccionables. **No** sustituye a curadores, conservadores, investigación de procedencia, valoración para seguros ni políticas de museo.

## Licencia

MIT © 2026 allyxzs. Mira [LICENSE](LICENSE).
