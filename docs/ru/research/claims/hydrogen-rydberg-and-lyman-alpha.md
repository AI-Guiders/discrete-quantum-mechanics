# Энергия Ридберга водорода и переход Лайман-альфа

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `chemistry` · **Сорт:** `M->T` · **Статус:** `stable` · **Порядок в DAG:** `115/189` · **Язык:** `ru-RU`

## Предпосылки

- [Алгебраическая формула α_fs ∈ Q(√2) и целая часть ⌊α_fs⁻¹⌋ = 137](15b-fine-structure-alpha-q-sqrt2.md)
- [Механизм массы покоя: внутренний зигзаг Arg-натяжения без фундаментального поля Хиггса](16-zigzag-mass-mechanism.md)

Для атома водорода ($Z = 1$) в размерности $d = 3$ с внутренним рангом квадратной грани $d_{\mathrm{in}}(\square) = 4$:


1.  энергия Ридберга и боровский масштаб длины волны равны


$$
E_{\mathrm{Ry}} = \mathrm{BE}_{\mathrm{H}} = \frac{\alpha_{\mathrm{fs}}^{d-1}}{d-1}\,m_e c^2 = \frac{\alpha_{\mathrm{fs}}^2}{2}\,m_e c^2, \qquad
\lambda_{\mathrm{Ry}} = 2\pi\,a_0\,\alpha_{\mathrm{fs}}^{-1};
$$


2.  энергия главного дипольного перехода Лайман-$\alpha$ ($n = 2 \to 1$) равна


$$
E_{\mathrm{Ly}\alpha} = \frac{d}{d_{\mathrm{in}}(\square)}\,E_{\mathrm{Ry}} = \frac{3}{4}\,E_{\mathrm{Ry}}.
$$

## Доказательство (`Text`): [Вывод энергии Ридберга и перехода Лайман-альфа](../proofs/hydrogen-rydberg-and-lyman-alpha-text.md)

*Источник:* [`docs/ru/making-of/vol3-cosmology/ch03.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol3-cosmology/ch03.md)

1.  В размерности $d = 3$ ([03](../claims/03-catalan-equation.md "")) характерный орбитальный импульс $1s$-состояния равен $p_1 = \alpha_{\mathrm{fs}} m_e c$, откуда кинетическая энергия связи равна $E_{\mathrm{Ry}} = \frac{p_1^2}{2 m_e} = \frac{\alpha_{\mathrm{fs}}^2}{2} m_e c^2 = \frac{\alpha_{\mathrm{fs}}^{d-1}}{d-1} m_e c^2$, а ридберговский масштаб длины волны равен $\lambda_{\mathrm{Ry}} = 2\pi a_0 \alpha_{\mathrm{fs}}^{-1}$.
2.  Переход $n = 2 \to 1$ соответствует разности долей $\frac{1}{1^2} - \frac{1}{2^2} = \frac{3}{4} = \frac{d}{d_{\mathrm{in}}(\square)}$, откуда $E_{\mathrm{Ly}\alpha} = \frac{3}{4} E_{\mathrm{Ry}}$.

## Следствия

- [Сверхтонкое расщепление водорода 21 см из лестницы масс и магнитного момента клики K_3](hydrogen-21cm-hyperfine-splitting-from-mass-ladder.md)
- [Энергия диссоциации молекулы водорода H_2](hydrogen-molecule-dissociation-h2.md)
- [Атомный эталон времени через период Ридберга водорода без G и цезия-133](rydberg-clock-ticks-without-g.md)

*[DAG]: Ориентированный ациклический граф
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
