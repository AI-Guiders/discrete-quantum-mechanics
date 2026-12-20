# Вывод аргументов, точная форма в Q(sqrt(2)) и оценка 137 < alpha_fs^-1 < 138

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `electrodynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [15b. Алгебраическая формула α_fs ∈ Q(√2) и целая часть ⌊α_fs⁻¹⌋ = 137](../claims/15b-fine-structure-alpha-q-sqrt2.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`book/sources/chapters/07-alpha.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/07-alpha.tex)

1. **Вынужденные геометрические аргументы:** по лемме [07b](../claims/07b-cuboctahedron-spheres-and-surface.md) отношение сфер кубооктаэдра $O_2(3)$ равно $\kappa = 1/\sqrt{2}$, откуда $\kappa^2 = 1/2$ и $\kappa^6 = 1/8$. По [15a](../claims/15a-coulomb-force-channels-m97.md) при $z = |O_2(3)| = 12$ имеем $\hat M = 1 + 12/\kappa^6 = 97$ и $d_{\mathrm{soft}} = (1 - \kappa^6)/\kappa^6 = 7$.
2. **Приведение $\alpha_{\mathrm{fs}}^{-1}$ к виду в $\mathbb{Q}(\sqrt{2})$:** подстановка $d_{\mathrm{soft}} = 7$, $\hat M = 97$, $\kappa = 1/\sqrt{2}$ (откуда $d_{\mathrm{soft}}\hat M = 679$, $d_{\mathrm{soft}}\hat M^2 = 65\,863$, $\kappa^3 = \sqrt{2}/4$) и умножение числителя и знаменателя обратной величины на $4$ дают точное представление:

    $$
    \alpha_{\mathrm{fs}}^{-1}
    = \frac{4\bigl(679^2 \cdot 97^2 - 8 - \frac{679}{4}\sqrt{2}\bigr)}{4 \cdot 65\,863 \cdot \frac{1}{\sqrt{2}}\bigl(679 + \frac{1}{\sqrt{2}}\bigr)}
    = \frac{17\,351\,739\,044 - 679\sqrt{2}}{131\,726 + 89\,441\,954\sqrt{2}} \in \mathbb{Q}(\sqrt{2}).
    $$

3. **Доказательство целой части $\lfloor \alpha_{\mathrm{fs}}^{-1} \rfloor = 137$:** поскольку $1{,}4142135 < \sqrt{2} < 1{,}4142136$, числитель лежит около $1{,}7351738 \times 10^{10}$, а знаменатель — около $1{,}2662178 \times 10^8$, откуда $\alpha_{\mathrm{fs}}^{-1} = 137{,}03599918685\ldots \in (137, 138)$ и $\lfloor \alpha_{\mathrm{fs}}^{-1} \rfloor = 137$ (машинно проверено в Lean 4 через рациональные границы на $\sqrt{2}$).
4. **Эпистемическая граница (статус анзаца):** как явно отмечено в `book/sources/chapters/07-alpha.tex`, сама дробно-рациональная комбинация от $(\hat M, \kappa, d_{\mathrm{soft}})$ является мотивированным анзацем разложения, а не единственно возможным выводом из локальной динамики; проверяется он совпадением с CODATA-2022 до $+7{,}2 \times 10^{-11}$ без подгоночных параметров.
