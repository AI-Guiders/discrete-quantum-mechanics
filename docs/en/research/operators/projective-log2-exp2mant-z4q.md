# Проективные операторы логарифма и рациональной степени на Z_4Q

!!! info "OKF / OSN Passport"
    - **Type:** `Operator` (`Operator`) · **Domain:** `model-theory` · **Sort:** `M` · **Status:** `stable` · **Language:** `ru-RU`
    - **Signature:** `Z_4Q x Z_4Q -> Z_4Q`
    - **File:** [`book/sources/glossary/formulas/f03_discrete_calculus_and_cohomology.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/glossary/formulas/f03_discrete_calculus_and_cohomology.tex)

## Prerequisites

- [Дискретный ротатор на кольце Z_4Q и целочисленные полярные координаты](../definitions/polar-rotator-zq.md)
- [Двусортная алгебраическая система по А. И. Мальцеву (M -> T)](../definitions/two-sorted-maltsev-model.md)
- [Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](../definitions/cuboctahedron-o2-3.md)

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

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
