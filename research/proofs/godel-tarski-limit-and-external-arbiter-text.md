---
type: Proof
title: "Вывод диагональной леммы Гёделя и теоремы Тарского внутри ФМТ"
description: "Диагональная подстановка p -> eval(p, p) и противоречие с отсутствием неподвижных точек у инверсии sigma."
status: stable
tags: [proof, text-proof, model-theory, godel, tarski, fmt, dqm]
domain: model-theory
sort: M
osn_kind: Proof
kind: Text
proves: "claims/godel-tarski-limit-and-external-arbiter.md"
file: "lean/Constructive/ModelTheoreticLimit.lean"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T06:52:00Z"
---

Если бы существовал внутренний код $p$, реализующий внешний оракул $\mathrm{oracle}(x) = \sigma(\mathrm{eval}(x, x))$, то диагональная подстановка $x = p$ давала бы $\mathrm{eval}(p, p) = \mathrm{oracle}(p) = \sigma(\mathrm{eval}(p, p))$, что невозможно, так как $\forall b,\; \sigma(b) \ne b$.
