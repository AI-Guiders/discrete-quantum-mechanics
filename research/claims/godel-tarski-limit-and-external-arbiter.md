---
type: Claim
title: "Теоремы Гёделя и Тарского внутри ФМТ и необходимость внешнего арбитража"
description: "В любом конечном внутреннем вычислителе (ФМТ) внешний семантический оракул без неподвижных точек невыразим никаким внутренним кодом, что обосновывает необходимость экспериментального арбитража."
status: stable
tags: [claim, theorem, model-theory, godel, tarski, fmt, oracle, dqm]
domain: model-theory
sort: M
osn_kind: Theorem
depends_on:
  - claims/01-no-external-observer.md
  - claims/post-completeness-and-3sat-channel-branching.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T06:50:00Z"
---

Для любого конечного внутреннего вычислителя в ФМТ и любой семантической инверсии без неподвижных точек ($\forall b,\; \sigma(b) \ne b$) внешний семантический оракул $\mathrm{oracle}(x) := \sigma(\mathrm{eval}(x, x))$ невыразим никаким внутренним синтаксическим кодом:

$$
\forall p: \quad \mathrm{eval}(p, p) \ne \mathrm{oracle}(p), \qquad
\mathrm{internalEval}\bigl(c,\, \mathrm{sub}(c, c)\bigr) \not\Longleftrightarrow \mathrm{oracleModels}\bigl(\mathrm{sub}(c, c)\bigr),
$$

что исключает замкнутую внутреннюю самоверификацию истинности без внешнего экспериментального арбитража.
