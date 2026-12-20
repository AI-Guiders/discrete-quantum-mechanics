---
type: Proof
title: Вывод размеров B-ДНК и обратимости чтеца большой бороздки
description: "Подстановка r_cov(H) в множители 9, 29, 54 и проверка взаимной однозначности вилок водородных связей в Z_4."
tags:
  - proof
  - text-proof
  - genetics
  - b-dna
  - major-groove
  - dqm
generated:
  by: opencode-go/gemini-4-argon
  at: "2026-12-20T17:03:00Z"
status: draft
domain: genetics
sort: "M->T"
osn_kind: Proof
kind: Text
proves: next-steps/b-dna-helix-geometry-and-major-groove-barcode.md
file: docs/ru/books/book1-monograph/ch07.md
language: ru-RU
---

1. Подстановка $r_{\mathrm{cov}}(\mathrm{H}) = a_0/\sqrt{2} \approx 0{,}37418\text{ \AA}$ ([ковалентные радиусы](../claims/covalent-radii-periods-1-to-3.md)) в инварианты $\mathrm{mod\_bits}(3) = 9$, $1 + 4 \cdot 7 = 29$ и $S_2(3) + S_1(3) = 42 + 12 = 54$ даёт $h_{\mathrm{stack}} = 3{,}368\text{ \AA}$, $R(\mathrm{C1'\text{--}C1'}) = 10{,}851\text{ \AA}$ и $D_{\mathrm{DNA}} = 20{,}21\text{ \AA}$ при $n_{\mathrm{turn}} = 12 - 2 = 10\text{ п.н./виток}$.
2. Четыре пары оснований различаются упорядоченным набором доноров/акцепторов и метильного шипа в большой бороздке, поэтому сопоставление вилок водородных связей $\mathrm{T}(0)\mapsto\mathrm{Ala}(3)$, $\mathrm{C}(1)\mapsto\mathrm{Glu}(19)$, $\mathrm{A}(2)\mapsto\mathrm{Gln}(15)$, $\mathrm{G}(3)\mapsto\mathrm{Arg}(2)$ на смещениях $6, 9, 12$ петли цинкового пальца ($12$ остатков при шаге $\mathrm{Cys}_2\text{--}\mathrm{His}_1 = N_\varphi = 13$) инъективно и имеет точный левый обратный `grooveReadOp`.
3. Для возникновения внефазового старт-кодона `AUG` на сдвиге рамки $+1$ или $+2$ предшествующий триплет обязан оканчиваться на `A` или `AU`; фиксация нечётного младшего бита третьей позиции ($b_3 \in \{\mathrm{C}, \mathrm{G}\}$) делает оба случая невозможными (`Теоремы 7.2(1), 7.3(3)` в `book1-monograph/ch07.md`).
