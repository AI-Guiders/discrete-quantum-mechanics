# Механизм массы покоя: внутренний зигзаг Arg-натяжения без фундаментального поля Хиггса

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M->T` · **Статус:** `stable` · **Порядок в DAG:** `37/172` · **Язык:** `ru-RU`

## Предпосылки

- [Бинарная занятость ячейки b(x) ∈ {0, 1}](../definitions/binary-occupancy.md)
- [Теорема A1: каузальность одношаговой эволюции на O_2(3)](08a-a1-causality.md)
- [Теорема A7: потолок плотности четверть-диска rho_q <= 4096](11a-a7-density-ceiling.md)
- [Алгебраическая формула α_fs ∈ Q(√2) и целая часть ⌊α_fs⁻¹⌋ = 137](15b-fine-structure-alpha-q-sqrt2.md)

## Утверждение

Инерция и масса покоя $m_{\mathrm{rest}}$ на микроуровне $\mathcal{M}$ не требуют отдельного скалярного поля Хиггса: они возникают как внутреннее запирание энергии локализованного топологического дефекта ([занятая ячейка $b = 1$](../definitions/binary-occupancy.md)) за счёт многократных отражений (зигзага) фазового потока в упругой ячейке $K_P$, а наблюдаемый в $\mathcal{T}$ бозон Хиггса $m_H \approx 125{,}31\ \mathrm{ГэВ}$ является вторичным макрорезонансом на восьмой ступени иерархии ослабления $\alpha_{\mathrm{fs}}^8$.

## Доказательство (`Text`): [Текстовое доказательство механизма массы через зигзаг Arg-натяжения](../proofs/16-zigzag-mass-mechanism-text.md)

*Источник:* [`book/sources/chapters/05-matter.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/05-matter.tex)

1.  Любой элементарный перенос по $12$ связям $O_2(3)$ идёт с одной и той же тактовой скоростью $c_0 = \Delta x/\Delta t = \sqrt{2}\,c$ ([08a](../claims/08a-a1-causality.md)). Когда дефект заперт в ячейке, перенос натыкается на модуль упругости среды $K_P = u_P$ ([11a](../claims/11a-a7-density-ceiling.md)) и испытывает внутренние отражения; осреднение этого зигзага макроприбором $\mathcal{T}$ считывается как замедление и масса покоя.

2.  Из минимального фазового шага $\Delta\phi_{\min} = 1/2$ рад за такт $\Delta t = t_P/\sqrt{2}$ следуют первичные кванты действия, энергии и массы одного $\mathrm{Arg}$-события:
    
    $$
    \mathcal{A}_0 = \frac{\hbar}{2}, \qquad E_0 = \frac{\mathcal{A}_0}{\Delta t} = \frac{E_P}{\sqrt{2}}, \qquad m_{\arg} = \frac{E_0}{c^2} = \frac{m_P}{\sqrt{2}}.
    $$

3.  Деление $m_{\arg}$ на объём ячейки Вороного $\mathrm{d}V = \ell_P^3/\sqrt{2}$ точно воспроизводит планковскую плотность ячейки без подгоночных констант Юкавы:
    
    $$
    \rho_{\mathrm{cell}} = \frac{m_{\arg}}{\mathrm{d}V} = \frac{m_P / \sqrt{2}}{\ell_P^3 / \sqrt{2}} = \frac{m_P}{\ell_P^3} = \mu_P.
    $$

4.  На масштабе электрослабого порога после $8$ битовых ступеней ослабления $\alpha_{\mathrm{fs}}^8$ ([15b](../claims/15b-fine-structure-alpha-q-sqrt2.md)) макроскопическая пена даёт шкалу $v = r^{-1/2}\alpha_{\mathrm{fs}}^8 E_0$ и $m_H^{(\mathrm{bare})} = \kappa^2 v = v/2$, что на $\sim 6{,}89\times 10^{16}$ порядков слабее первичного кванта $E_0$.

## Следствия

- [Энергия Ридберга водорода и переход Лайман-альфа](hydrogen-rydberg-and-lyman-alpha.md)
- [2026-12-20: Масса без Хиггса, клики C_13 и Стандартная модель без пи^3](../diary/2026-12-20-07-zigzag-mass-and-c13-layers.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
