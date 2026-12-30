# Оператор макроизмерения B_N (прибор разрешения N >= 1)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Operator` (`Operator`) · **Домен:** `model-theory` · **Сорт:** `M->T` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Сигнатура:** `F(Lambda_FCC) -> T`
    - **Файлы:** [`lean/MtCarrier/Spec.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/Spec.lean) · [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

## Предпосылки

- [Двусортная алгебраическая система по А. И. Мальцеву (M -> T)](../definitions/two-sorted-maltsev-model.md)
- [Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](../definitions/cuboctahedron-o2-3.md)

**Оператор измерения (макроприбор) $\mathcal{B}_N$** с целым параметром разрешения $N \ge 1$ — линейный трансляционно-инвариантный оператор усреднения на решётке Браве $\Lambda_{\mathrm{FCC}}$, отображающий микрополе $F$ сорта $\mathcal{M}$ в наблюдаемые показания сорта $\mathcal{T}$ ([определение](../definitions/two-sorted-maltsev-model.md)):

$$
\mathcal{B}_N[F]\,(x) = \sum_{y \in \Lambda_{\mathrm{FCC}}} W_N(x - y)\, F(y),
$$

где рациональное ядро $W_N(z)$ равно доле $2N$-шаговых блужданий на координационной оболочке $O_2(3)$, суммирующихся в вектор $z$:

$$
W_N(z) = 12^{-2N}\, \#\Bigl\{\, \gamma \in O_2(3)^{2N} \;\Big|\; \sum_{j=1}^{2N} \gamma_j = z \,\Bigr\}, \qquad \sum_{z \in \Lambda_{\mathrm{FCC}}} W_N(z) = 1.
$$

## Физический смысл параметра $N$

1.  $N \ge 1$ задаёт конечную пространственную и временную апертуру измерительного прибора (число элементарных ячеек/тактов в окне усреднения).
2.  При любом конечном $N \ge 1$ веса $12^{2N} W_N(z) \in \mathbb{Z}_{\ge 0}$ остаются строго целыми, а сама операция $\mathcal{B}_N$ реализует $\pi_{\mathcal{M}\to\mathcal{T}}$ без обращения к $\mathbb{R}$.

## Следствия

- [Точная коммутативность оператора измерения B_N при конечном N >= 1](../claims/14-measurement-commutativity-bn.md)
- [Спектральная необратимость B_N и пятичастная классификация обратного оператора](../claims/14b-measurement-bn-inverse-decomposition.md)
- [Планковская сшивка естественных единиц с системой СИ через kappa = 1/sqrt(2)](../claims/18b-planck-si-bridge.md)
- [Лемма: подавление квантового давления Бома O(eta * chi) при длинных волнах](../claims/19-bohm-pressure-lemma.md)
- [Макропредел Гинзбурга–Ландау и нелинейное уравнение Шрёдингера](../claims/19b-ginzburg-landau-and-nlse.md)
- [Гравитация как упругая деформация океана и дискретный тензор Эйнштейна](../claims/20a-gravity-elastic-regge-einstein.md)
- [Инфракрасный порог сильной связи alpha_s^(IR) = 123/1024 и размерная трансмутация](../claims/alpha-s-ir-threshold-and-dimensional-transmutation.md)
- [Линейная динамика ФМТ в классе P и необратимость макропроекции](../claims/fmt-linear-dynamics-and-projection-irreversibility.md)
- [Регулярное решёточное туннелирование cosh(kappa_tun * h_L) - 1 = u](../claims/lattice-tunneling-arccosh.md)
- [Гидродинамический предел Навье–Стокса в сорте T](../claims/navier-stokes-hydrodynamic-limit.md)
- [Двухфотонное время жизни пара-позитрония и масштабный мост аннигиляции M -> T (серия CE-A)](../claims/para-positronium-two-photon-lifetime-and-dipole-bridge.md)
- [Пороговое происхождение правила Борна на 13 фазовых классах вакуума](../claims/threshold-born-rule.md)
- [Постоянная тонкой структуры α_fs (сорт T)](../definitions/fine-structure-constant-t.md)
- [Калибровочная связность (сорт T)](../definitions/gauge-connection-t.md)
- [Голономия (сорт T)](../definitions/holonomy-t.md)
- [Световой конус (сорт T)](../definitions/light-cone-t.md)
- [Осреднение с биномиальным ядром](../definitions/soft-readout-binomial-kernel.md)
- [Макроскопическая скорость света c (сорт T)](../definitions/speed-of-light-t.md)
- [Спинор (сорт T)](../definitions/spinor-t.md)
- [Вихрь (сорт T)](../definitions/vortex-t.md)
- [Число намотки (сорт T)](../definitions/winding-number-t.md)
- [Мировая линия (сорт T)](../definitions/world-line-t.md)
- [Теория измерений (двусортная: прибор B_N в M и классический предел в T)](../theories/measurement-theory.md)

*[FCC]: Гранецентрированная кубическая решётка (Face-Centered Cubic)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[ФМТ]: Физическая машина Тьюринга
