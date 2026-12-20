---
type: Proof
title: "Вывод симметрии h_ij = h_ji и подсчёт d(d+1)/2 = 6 компонент"
description: "Коммутативность e_i e_j = e_j e_i в звёздном усреднении и подсчёт диагональных и наддиагональных элементов матрицы d x d."
status: stable
tags: [proof, lemma, gravity, strain-tensor, symmetry, dqm]
domain: gravity
sort: M->T
osn_kind: Proof
kind: Text
proves: "claims/20f-symmetric-strain-tensor-dof-lemma.md"
file: "book/sources/chapters/06-si-sm.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T09:40:00Z"
---

1. **Симметрия $h_{ij} = h_{ji}$:** по определению звёздного тензора деформации ([20a](../claims/20a-gravity-elastic-regge-einstein.md)) на оболочке $O_2(3)$:

    $$
    h_{ij} = \frac{2d}{|O_2(3)|}\sum_{e \in O_2(3)} \varepsilon_e\,\hat e_i \hat e_j.
    $$

    В силу коммутативности умножения вещественных компонент направляющих векторов $\hat e_i \hat e_j = \hat e_j \hat e_i$ для каждой пары индексов $(i, j)$ выполняется $h_{ij} = h_{ji}$.
2. **Число независимых компонент:** симметричная матрица размера $d \times d$ полностью задаётся своими $d$ диагональными элементами $h_{ii}$ ($1 \le i \le d$) и $\binom{d}{2} = \frac{d(d - 1)}{2}$ строго наддиагональными элементами $h_{ij}$ ($1 \le i < j \le d$):

    $$
    \dim_{\mathrm{sym}}(h) = d + \frac{d(d - 1)}{2} = \frac{d(d + 1)}{2}.
    $$

    При $d = 3$ это даёт $\frac{3 \cdot 4}{2} = 6$, что совпадает с числом квадратных граней $|\square| = 6$ кубооктаэдра $O_2(3)$.
