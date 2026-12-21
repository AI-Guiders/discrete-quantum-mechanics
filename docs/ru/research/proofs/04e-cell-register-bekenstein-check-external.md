# Предел Бекенштейна: внешнее доказательство (Bekenstein, 1981)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `gravity` · **Сорт:** `M->T` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Сверка разрядности регистра ячейки с пределом Бекенштейна: девять бит укладываются, ⌊B_V⌋ = 9](../claims/04e-cell-register-bekenstein-check.md)
    - **Вид доказательства:** `External`
    - **Внешняя ссылка:** [https://doi.org/10.1103/PhysRevD.23.287](https://doi.org/10.1103/PhysRevD.23.287)
    - **Публикация:** Bekenstein, J. D. (1981). Universal upper bound on the entropy-to-energy ratio for bounded systems. Physical Review D, 23(2), 287–298.
    - **Wikidata / Справочники:** [Предел Бекенштейна (`Q815018`)](https://www.wikidata.org/wiki/Q815018)

**Формулировка (предел Бекенштейна, Jacob D. Bekenstein, 1981):** для системы, которую можно заключить в шар радиуса $R$, с полной энергией $E$ (включая энергию покоя)

$$
S \le \frac{2\pi k_B R E}{\hbar c},
\qquad\text{в битах:}\qquad
B = \frac{S}{k_B \ln 2} \le \frac{2\pi R E}{\hbar c \ln 2}.
$$

**Источники.** Статья: J. D. Bekenstein, «Universal upper bound on the entropy-to-energy ratio for bounded systems», Physical Review D 23(2), 287–298 (15 января 1981), doi:10.1103/PhysRevD.23.287; выходные данные сверены по Crossref, та же запись есть в библиографии книг (`bekenstein1981`). Форма неравенства сверена с энциклопедической статьёй «Bekenstein bound», которая прямо возводит универсальную форму $S \le 2\pi k R E/\hbar c$ к этой статье 1981 года. В книгах та же форма — глоссарий `g12-015`, `g12-016`.

**Как применяется в [сверке](../claims/04e-cell-register-bekenstein-check.md).** В точке $R = a = \ell_P$, $E = E_P = \hbar c/a$ правая часть превращается в $2\pi/\ln 2$: в ней не остаётся ни одной размерной величины.

Условие гравитационного не-схлопывания $E \le Rc^4/(2G)$ и энтропия чёрной дыры $S = k_B A/(4\ell_P^2)$ к пределу Бекенштейна не относятся: энциклопедическая статья приводит энтропию чёрной дыры под собственным именем, а в книгах оба утверждения идут в том же пропуске «Неравенства Бекенштейна». Объект и его имя описаны в [карточке Entity «Предел Бекенштейна»](../entities/bekenstein-bound.md).

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
