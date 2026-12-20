# Вывод аргументов, сведение к задаче в Q(sqrt(2)) и статус анзаца alpha_fs

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `electrodynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Алгебраическая формула α_fs ∈ Q(√2) и целая часть ⌊α_fs⁻¹⌋ = 137](../claims/15b-fine-structure-alpha-q-sqrt2.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`book/sources/chapters/07-alpha.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/07-alpha.tex)

По лемме [07b](../claims/07b-cuboctahedron-spheres-and-surface.md "") отношение вписанной и описанной сфер кубооктаэдра $O_2(3)$ равно $\kappa = 1/\sqrt{2}$, откуда $\kappa^2 = 1/2$ и $\kappa^6 = 1/8$. По теореме [15a](../claims/15a-coulomb-force-channels-m97.md "") при $z = |O_2(3)| = 12$ эти геометрические инварианты однозначно фиксируют число каналов силы и показатель мягкой грани:


$$
\hat M = 1 + \frac{z}{\kappa^6} = 97, \qquad d_{\mathrm{soft}} = \frac{1 - \kappa^6}{\kappa^6} = 7.
$$


Подстановка $(\hat M, d_{\mathrm{soft}}, \kappa) = (97, 7, 1/\sqrt{2})$ в формулу утверждения и доказательство оценки $137 < \alpha_{\mathrm{fs}}^{-1} < 138$ выполнены в задаче [приведения $\alpha_{\mathrm{fs}}^{-1}$ к $\mathbb{Q}(\sqrt{2})$](../problems/alpha-fs-q-sqrt2-reduction.md ""):


$$
\alpha_{\mathrm{fs}}^{-1} = \frac{17\,351\,739\,044 - 679\sqrt{2}}{131\,726 + 89\,441\,954\sqrt{2}} = 137{,}03599918685\ldots \in (137, 138).
$$


Как явно отмечено в `book/sources/chapters/07-alpha.tex`, сама дробно-рациональная комбинация от $(\hat M, \kappa, d_{\mathrm{soft}})$ является мотивированным анзацем разложения, а не единственно возможным выводом из локальной динамики; проверяется он совпадением с CODATA-2022 до $+7{,}2 \times 10^{-11}$ без подгоночных параметров.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
