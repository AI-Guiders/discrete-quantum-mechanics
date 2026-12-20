---
type: Claim
title: Аллометрическая лестница (k - 1)/k для режимов метаболизма
description: "Показатели метаболического масштабирования задаются лестницей (k - 1)/k по k в {d, d_in(square), d_out(E)} = {3, 4, 5}: 2/3 (Рубнер), 3/4 (Клайбер) и 4/5."
tags:
  - claim
  - hypothesis
  - biology
  - allometry
  - kleiber-law
  - metabolism
  - dqm
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T17:45:00Z"
status: draft
domain: biology
sort: "M->T"
osn_kind: Hypothesis
depends_on:
  - claims/17a-c13-clique-atlas-k4-k5.md
  - next-steps/24b-tetrapyrrole-biometal-selection.md
language: ru-RU
---

Геометрическая лестница $(k - 1)/k$ на трёх симплициальных параметрах $k \in \{d,\, d_{\mathrm{in}}(\square),\, d_{\mathrm{out}}(E)\} = \{3, 4, 5\}$ сопоставляется трём режимам метаболического скейлинга ($B \propto M^{\beta_{\mathrm{met}}}$):

$$
\beta_{\mathrm{met}}(3) = \frac{2}{3}\ (\text{поверхностный}), \qquad
\beta_{\mathrm{met}}(4) = \frac{3}{4}\ (\text{сосудистый Клайбера}), \qquad
\beta_{\mathrm{met}}(5) = \frac{4}{5}\ (\text{высоконагруженный}).
$$

## Открытый шаг (причина статуса `draft`)

Показатель $2/3$ следует из евклидова отношения поверхности к объёму в $d = 3$, однако показатели $3/4$ и $4/5$ требуют гидродинамического вывода из минимизации диссипации в иерархической ветвящейся транспортной сети (аналог модели Уэста–Брауна–Энквиста), а не прямого подставления степеней графа $d_{\mathrm{in}}(\square) = 4$ и $d_{\mathrm{out}}(E) = 5$.
