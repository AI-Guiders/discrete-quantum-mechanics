# Сводная шкала длин от планковской ячейки до макромира

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Proposition`) · **Домен:** `quantum-dynamics` · **Сорт:** `M->T` · **Статус:** `stable` · **Порядок в DAG:** `166/187` · **Язык:** `ru-RU`
    - **Файл:** [`book/sources/chapters/06-si-sm.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/06-si-sm.tex)

## Предпосылки

- [Три слоя плотности и минимальный радиус одевания ореола R_dress = dx](16b-floor1-dressing-radius-and-cloud.md)
- [Электрослабая полка Этажа 2 и лестница масс v, m_H, m_t](electroweak-scale-and-higgs-mass-ladder.md)
- [Ступени масс протона и электрона и инфракрасная кулоновская лестница](proton-and-electron-mass-ladder.md)
- [Ковалентные радиусы первых трёх периодов и кратных связей](covalent-radii-periods-1-to-3.md)

## Утверждение

Последовательность характерных масштабов при $\mathrm{coord} = 12$ и $\alpha_{\mathrm{fs}}^{-1} \approx 137{,}036$ имеет вид:

| $k$ | $\lambda/\ell_P$ | $\log_{10}(\lambda/\ell_P)$ | степень $\alpha_{\mathrm{fs}}$ | физический объект | уровень |
| --- | --- | --- | --- | --- | --- |
| 0 | $1$ | $0$ | $m_P$ | планковская ячейка ($\lambda = \ell_P$) | $\mathcal{M}$ |
| 1 | $12$ | $1{,}1$ | --- | каузальная звезда из 12 соседей; [радиус одевания $R_{\mathrm{dress}} = a$](16b-floor1-dressing-radius-and-cloud.md) | $\mathcal{M}$ |
| 2 | $144$ | $2{,}2$ | --- | вторая координационная сфера ($N_{\mathrm{shell}}(2) = 42$) | $\mathcal{M}$ |
| 3 | $1728$ | $3{,}2$ | --- | нижняя граница лептонного окна этажа 1 | $\mathcal{M}$ |
| 4 | $2{,}07 \times 10^{4}$ | $4{,}3$ | --- | средняя полоса лептонного этажа | $\mathcal{M}$ |
| 5 | $2{,}49 \times 10^{5}$ | $5{,}4$ | --- | верхняя граница лептонного окна ($B = 0$) | $\mathcal{M}$ |
| 6 | $4{,}95 \times 10^{16}$ | $16{,}7$ | $\alpha_{\mathrm{fs}}^{-8}$ | [электрослабый масштаб $v$ и барионные клики $K_3$](electroweak-scale-and-higgs-mass-ladder.md) | $\mathcal{M} \to \mathcal{T}$ |
| 7 | $\alpha_{\mathrm{fs}} N_c$ | $20{,}2$ | $\alpha_{\mathrm{fs}}^{-9} N_\varphi$ | [классический радиус $r_e$ и масштаб протона](proton-and-electron-mass-ladder.md) | $\mathcal{M}$–$\mathcal{T}$ |
| 8 | $N_c$ | $22{,}4$ | $\alpha_{\mathrm{fs}}^{-10} N_\varphi$ | комптоновский якорь электрона $\lambda_C$ | $\mathcal{M} \to \mathcal{T}$ |
| 9 | $N_{a0} = \mathrm{round}(N_c/\alpha_{\mathrm{fs}})$ | $24{,}5$ | $\alpha_{\mathrm{fs}}^{-11} N_\varphi$ | боровский радиус атома водорода $a_0$ | $\mathcal{T}$ |
| 10 | $N_c/\alpha_{\mathrm{fs}}^{2}$ | $26{,}6$ | $\alpha_{\mathrm{fs}}^{-12} N_\varphi$ | [ковалентные связи и упаковка](covalent-radii-periods-1-to-3.md) | $\mathcal{T}$ |
| 11–13 | $10^{28} \ldots 10^{33}$ | $28{,}8 \ldots 33{,}1$ | $\alpha_{\mathrm{fs}}^{-13 \ldots -15}$ | биомолекулы, катушки хроматина, клетка, ткань | $\mathcal{T}$ |
| 14 | $\sim 10^{35}$ | $35{,}3$ | $\alpha_{\mathrm{fs}}^{-16}$ | макроскопический метр, гидродинамика тела | $\mathcal{T}$ |
| 15 | $\lambda \gg \sigma_R a$ | --- | --- | непрерывный предел огрубления (теорема t-cr) | $\mathcal{T}$ |

Различие внутреннего радиуса одевания ядра электрона $R_{\mathrm{dress}} = a$ на первой сфере ($k = 1$) и его инфракрасной комптоновской длины $\lambda_C = N_c \ell_P$ ($k = 8$): первый — размер неразложимой топологической сердцевины на $\mathcal{M}$, вторая — масштаб стационарной волны.

*[DAG]: Ориентированный ациклический граф
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
