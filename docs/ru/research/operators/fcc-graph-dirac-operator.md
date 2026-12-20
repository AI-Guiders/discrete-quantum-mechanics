# Графовый оператор Дирака H_Dirac^FCC(Z) на координационных сферах ГЦК

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Operator` (`Operator`) · **Домен:** `chemistry` · **Сорт:** `M|T` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Сигнатура:** `l^2(S_k)^2 -> l^2(S_k)^2`
    - **Файлы:** [`lean/MtCarrier/MendeleevPeriodicTable.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/MendeleevPeriodicTable.lean) · [`docs/ru/making-of/vol5-chemistry/ch01.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol5-chemistry/ch01.md)

## Предпосылки

- [Двусортная алгебраическая система по А. И. Мальцеву (M -> T)](../definitions/two-sorted-maltsev-model.md)
- [Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](../definitions/cuboctahedron-o2-3.md)
- [Гранецентрированная кубическая решётка Lambda_FCC](../definitions/fcc-lattice.md)
- [Алгебраическая формула α_fs ∈ Q(√2) и целая часть ⌊α_fs⁻¹⌋ = 137](../claims/15b-fine-structure-alpha-q-sqrt2.md)

**Графовый оператор Дирака $\mathcal{H}_{\mathrm{Dirac}}^{\mathrm{FCC}}(Z)$** — блочный самосопряжённый оператор на гильбертовом пространстве радиальных двухкомпонентных спиноров по координационным сферам $S_k$ ($N_{\mathrm{shell}}(0) = 1$, $N_{\mathrm{shell}}(k) = 10k^2 + 2$ при $k \ge 1$) решётки $\Lambda_{\mathrm{FCC}}$ ([определение ГЦК](../definitions/fcc-lattice.md "")):


$$
\mathcal{H}_{\mathrm{Dirac}}^{\mathrm{FCC}}(Z) =
\begin{pmatrix}
I - Z\alpha_{\mathrm{fs}}\,G_{\mathrm{FCC}} & D_{\mathrm{FCC}}^\dagger \\
D_{\mathrm{FCC}} & -I - Z\alpha_{\mathrm{fs}}\,\overline{G}_{\mathrm{FCC}}
\end{pmatrix}.
$$


## Структура компонент и устранение сингулярности $Z = 137$

1.  **Дискретный гармонический потенциал $G_{\mathrm{FCC}}(k)$:** определяется точным балансом потока Гаусса через $E(k-1 \leftrightarrow k) = 12(3k^2 - 3k + 1)$ межсферных рёбер и конечен в ядре $k = 0$:
   
       $$
       G_{\mathrm{FCC}}(k) = \sum_{m=k+1}^{\infty} \frac{3}{3m^2 - 3m + 1}, \qquad
       G_{\mathrm{FCC}}(0) = 3 + G_{\mathrm{FCC}}(1) < \infty.
       $$
2.  **Межсферный оператор переноса $D_{\mathrm{FCC}}$:** связывает соседние координационные сферы $S_{k-1} \leftrightarrow S_k$ с весами, пропорциональными $\sqrt{E(k-1 \leftrightarrow k) / N_{\mathrm{shell}}(k)}$.
3.  **Самосопряжённость при всех $Z \in \mathbb{N}$:** благодаря конечности $G_{\mathrm{FCC}}(0)$ оператор $\mathcal{H}_{\mathrm{Dirac}}^{\mathrm{FCC}}(Z)$ не имеет точечной континуальной особенности $-Z\alpha_{\mathrm{fs}}/r$ и сохраняет строго вещественный спектр вплоть до $Z = 137$ и выше, переходя при макроосреднении в континуальный оператор Дирака сорта $\mathcal{T}$.

## Следствия

- [Дискретная функция Грина и самосопряжённость графового оператора Дирака на ГЦК](../claims/fcc-dirac-green-function.md)

*[FCC]: Гранецентрированная кубическая решётка (Face-Centered Cubic)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[ГЦК]: Гранецентрированная кубическая решётка
