---
type: Proof
title: "Текстовое доказательство синонимичности 14/16 и сохранения октетов Румера"
description: "8 стеблей Октета I + 6 из 8 стеблей Октета II (исключения AU*, UG*) и биекция 41 на 4 x 16."
status: stable
tags: [proof, text-proof, genetics, rumer, dqm]
domain: genetics
sort: M
osn_kind: Proof
kind: Text
proves: "claims/z4-rumer-synonymy-14-of-16.md"
file: "book/sources/chapters/06-stage6-biology.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T05:00:00Z"
---

1. В [определении регистра оснований и октетов Румера](../definitions/z4-base-register-and-rumer-octets.md) $8$ стеблей Октета I полностью вырождены по 3-й букве.
2. В Октете II пурин/пиримидиновый сдвиг $b_3 \mapsto b_3 \oplus 1$ сохраняет смысл для $6$ из $8$ стеблей (исключения — `AU*` и `UG*`), что в сумме даёт $14/16$ стеблей ($60/64$ кодонов).
3. Под действием шага $41$ на циклической таблице $4 \times 16$ инволюция $R(s) = s \oplus 15$ сохраняет октетную принадлежность на $12/16$ стеблей, задавая наблюдаемую асимметрию расщепления 3-й позиции исключительно внутри Октета II.
