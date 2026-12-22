# Континуальный предел прибора: T-CR и T-CL

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `92/181` · **Язык:** `ru-RU`
    - **Файл:** [`book/sources/chapters/04-macro.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/04-macro.tex)

## Предпосылки

- [Следствие: мощность фазовой группы N_ring = 512 (Z/512Z)](04a-z512-phase-ring.md)
- [Обратимость и двухтактовость локальной эволюции](02c-reversible-two-step-evolution.md)

## Утверждение

**T-CR.** Континуум не постулат микроуровня $M$: при фиксированной $\ell_P$ и радиусе осреднения $R \ge 1$ любой прибор с ядром $\mathcal{B}$ (условия C0–C4) видит поле, неотличимое от непрерывного на шкалах $\lambda \gg \sigma_R \ell_P$, с относительной ошибкой $O\bigl((\sigma_R \ell_P / \lambda)^4\bigr)$.

**T-CL.** На слое $T$ при фиксированных $dh$, $dt$ на $M$ «классика» — предел по масштабу наблюдателя, а не по $dh \to 0$. Пусть $R$ — радиус осреднения (осреднение с биномиальным ядром), $\sigma_R^2 = R/2$ на product-срезе, $\lambda$ — длина волны наблюдаемой моды,

$$
\varepsilon = \frac{\sigma_R \, dh}{\lambda}, \qquad \chi = \Bigl(\frac{dh}{\lambda}\Bigr)^2 .
$$

При $\varepsilon \ll 1$, $\chi \ll 1$ и посылках T-CR и гидроопределения (изотропное ядро глубины $2$ на кубооктаэдре):

1.  **Спектр.** $|\widehat W_R(k) - G_R(k)| / G_R(k) = O(\varepsilon^4)$ при $k \sim 2\pi \, dh / \lambda$.
2.  **Лапласиан.** $(K^{*R} - I)\,\Phi = \tfrac{2R}{3}\, dh^2 \nabla^2 \Phi + O(\varepsilon^4 |\Phi|)$ в инфракрасной области.
3.  **Динамика.** Эффективное уравнение NLSE/GL с вязкостью $\nu$ и остатком $O(\varepsilon^4)$ (разложение насыщающей фазы на медленном $\Phi$).
4.  **Гидро.** Madelung-разложение даёт continuity + Euler/NS; квантовое давление Бома $Q_{\mathrm{Bohm}} = O(\chi)$ на гладких модах; при доминировании инерции и $\nu \nabla^2 \mathbf{v}$ над $Q_{\mathrm{Bohm}}$ — классическая гидродинамика.

Радиус осреднения $R$ задаётся ядром [осреднения с биномиальным ядром](../definitions/soft-readout-binomial-kernel.md); поле $z$, на котором работает прибор, — [обратимая двухшаговая эволюция](02c-reversible-two-step-evolution.md).

*[DAG]: Ориентированный ациклический граф
*[NLSE]: Нелинейное уравнение Шрёдингера
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
