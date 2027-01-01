---
type: Proof
title: "Вывод билинейности операторов окружения"
description: "Пошаговый вывод аддитивности по конкатенации списков окружения и однородности по кратности для конечных сумм ζ_real и ζ_imag."
status: stable
tags: [proof, text-proof, chemistry, multibody, holonomy, dqm]
domain: chemistry
sort: M
osn_kind: Proof
kind: Text
proves: "claims/multibody-holonomy-bilinear-operators.md"
file: "lean/MtCarrier/MendeleevPeriodicTable.lean"
language: ru-RU
generated:
  by: opencode/gemini-helium
  at: "2027-01-01T11:30:00Z"
---

1. **Представление в виде конечных сумм:** для фиксированного центрального узла $\mu_x$ и конечного списка соседей $\mathrm{env} = [e_1, \dots, e_m]$ операторы окружения имеют вид
   $$\zeta_{\mathrm{real}}(\mu_x, \mathrm{env}) = \sum_{e \in \mathrm{env}} w_{\mathrm{real}}(\mu_x, e), \qquad \zeta_{\mathrm{imag}}(\mu_x, \mathrm{env}) = \sum_{e \in \mathrm{env}} w_{\mathrm{imag}}(\mu_x, e),$$
   где локальные вклады $w_{\mathrm{real}}, w_{\mathrm{imag}}$ зависят только от пары $(\mu_x, e)$ и не зависят от остальных элементов списка.
2. **Аддитивность по конкатенации $\mathrm{env}_1 \mathbin{++} \mathrm{env}_2$:** индукцией по первому списку $\mathrm{env}_1$:
   - база $\mathrm{env}_1 = []$: $\sum_{e \in \mathrm{env}_2} w = 0 + \sum_{e \in \mathrm{env}_2} w$;
   - шаг $\mathrm{env}_1 = h :: t$: $w(\mu_x, h) + \sum_{e \in t \mathbin{++} \mathrm{env}_2} w = w(\mu_x, h) + \sum_{e \in t} w + \sum_{e \in \mathrm{env}_2} w$.
   То же равенство выполнено для $\zeta_{\mathrm{imag}}$.
3. **Однородность по кратности $\alpha \in \mathbb{N}$:** повторение списка окружения $\alpha$ раз даёт сумму из $\alpha$ одинаковых слагаемых, т. е. $\alpha \cdot \zeta(\mu_x, \mathrm{env})$. Объединение (2) и (3) даёт точную линейность по суперпозиции $\alpha\,\mathrm{env}_1 \mathbin{++} \beta\,\mathrm{env}_2$ без приближений. Машинная проверка: `lean/MtCarrier/MendeleevPeriodicTable.lean`.
