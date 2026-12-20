---
type: Proof
title: "Конечная проверка инверсии grooveReadOp(grooveSynthOp(b)) = b и отсутствия внефазового (2, 0, 3)"
description: "Инъективность отображения Z_4 -> {3, 19, 15, 2} и невозможность равенств b_3 = 0 (сдвиг +1) и b_3 = 2 (сдвиг +2) при b_3 mod 2 = 1."
tags:
  - proof
  - text-proof
  - genetics
  - z4-register
  - frame-protection
  - dqm
status: stable
domain: genetics
sort: M
osn_kind: Proof
kind: Text
proves: claims/z4-groove-barcode-bijection-and-frame-protection.md
file: lean/MtCarrier/MendeleevPeriodicTable.lean
language: ru-RU
---

1. Четыре образа $\mathrm{grooveSynthOp}(3, b) \in \{3, 19, 15, 2\} \subset \{0, \dots, 20\}$ попарно различны, поэтому индикаторная сумма `grooveReadOp` восстанавливает $b$ на всех $b \in \{0, 1, 2, 3\}$.
2. Старт-триплет в $\mathbb{Z}_4^3$ имеет вид $(2, 0, 3)$. Для появления $(2, 0, 3)$ при сдвиге $+1$ $(b_2, b_3, b_4) = (2, 0, 3)$ требуется $b_3 = 0$, а при сдвиге $+2$ $(b_3, b_4, b_5) = (2, 0, 3)$ требуется $b_3 = 2$. Поскольку в каноническом наборе из $20$ триплетов выполнено $b_3 \in \{1, 3\}$ ($b_3 \bmod 2 = 1$), оба условия невозможны ни на одной из $20 \times 20 = 400$ пар (`OntogenyMutagenesis.lean` и `MendeleevPeriodicTable.lean`).
