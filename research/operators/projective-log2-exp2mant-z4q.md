---
type: Operator
title: "Проективные операторы логарифма и рациональной степени на Z_4Q"
description: "Log2_{d,Q}(k,μ) и Exp2Mant_{d,Q}(r) на кольце Z/4QZ с кубической гомогенностью Log2_{d,KQ}(k,Kμ) ≡ K³·Log2_{d,Q}(k,μ); значения логарифмов (203/128, 359/128, 474/203) и обращение Хаусдорфа → (3, 7, 13)."
status: stable
tags: [operator, log2, z4q, projective, dqm]
domain: model-theory
sort: M
osn_kind: Operator
signature: "Z_4Q x Z_4Q -> Z_4Q"
language: ru-RU
depends_on:
  - definitions/polar-rotator-zq.md
  - definitions/two-sorted-maltsev-model.md
  - definitions/cuboctahedron-o2-3.md
file: "book/sources/glossary/formulas/f03_discrete_calculus_and_cohomology.tex"
generated:
  by: opencode/mimo-v2.6-flash-free
  at: "2026-12-22T07:02:00Z"
---

# Проективные операторы логарифма и степени на $\mathbb{Z}/4Q\mathbb{Z}$

**Проективный логарифм** на кольце $Z_4Q$ (функции $\mathcal{C}_Q$, $\mathcal{S}_Q$ — [дискретный ротатор](../definitions/polar-rotator-zq.md)):

$$
\operatorname{Log2}_{d,Q}(k, \mu) := d_{\mathrm{in}}(\square) \, |\triangle(d)| \, Q^2 \bigl(kQ + \mathcal{S}_Q(\mu)\bigr) + \mathcal{C}_Q(\mu) \mathcal{S}_Q(\mu) \Bigl( \bigl(|O_2(d)| - \mu_{\mathrm{vac}}(d)\bigr) Q + d \bigl(\mathcal{C}_Q(\mu) - \mathcal{S}_Q(\mu)\bigr) \Bigr)
$$

**Проективная рациональная степень** (мантисса):

$$
\operatorname{Exp2Mant}_{d,Q}(r) := d_{\mathrm{in}}(\square) \, |\triangle(d)| \, Q^2 \, \mathcal{S}_Q(r) - \mathcal{C}_Q(r) \mathcal{S}_Q(r) \Bigl( \bigl(|O_2(d)| - \mu_{\mathrm{vac}}(d)\bigr) Q - d \bigl(\mathcal{C}_Q(r) - \mathcal{S}_Q(r)\bigr) \Bigr)
$$

**Кубическая гомогенность и определение логарифма:**

$$
\operatorname{Log2}_{d, KQ}(k, K\mu) \equiv K^3 \operatorname{Log2}_{d, Q}(k, \mu), \qquad
\log_a(b) = \frac{\operatorname{Log2}_{d, Q}(b)}{\operatorname{Log2}_{d, Q}(a)} .
$$

**Числовые значения:**

$$
\bigl(\log_2 3,\ \log_2 7,\ \log_3 13\bigr) = \Bigl(\frac{203}{128},\ \frac{359}{128},\ \frac{474}{203}\Bigr), \qquad
\bigl(\sqrt{2},\ \sqrt{3},\ 16^{3/4}\bigr) = \Bigl(\frac{181}{128},\ \frac{111}{64},\ 8\Bigr) .
$$

**Обращение Хаусдорфа:**

$$
\bigl(2^{203/128},\ \operatorname{round}(2^{359/128}),\ 3^{474/203}\bigr) = (3,\ 7,\ 13) .
$$

Инварианты $\mu_{\mathrm{vac}}(d)$ и $|O_2(d)|$, $d_{\mathrm{in}}(\square)$, $|\triangle(d)|$ — из [двухсортной модели Мальцева](../definitions/two-sorted-maltsev-model.md) и [кубооктаэдра $O_2(3)$](../definitions/cuboctahedron-o2-3.md).
