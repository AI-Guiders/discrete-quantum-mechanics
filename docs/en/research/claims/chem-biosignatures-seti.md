# Астрофизические биосигнатуры трёх окон и реперные частоты SETI

!!! info "OKF / OSN Passport"
    - **Type:** `Claim` (`Corollary`) · **Domain:** `chemistry` · **Sort:** `M` · **Status:** `stable` · **DAG order:** `87/181` · **Language:** `ru-RU`
    - **File:** [`book/sources/volumes/vol-chemistry-body.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/volumes/vol-chemistry-body.tex)

## Prerequisites

- [Следствие: мощность фазовой группы N_ring = 512 (Z/512Z)](04a-z512-phase-ring.md)
- [Теорема A16: стационарность фермионного запрета Паули](11e-a16-pauli-exclusion.md)

## Утверждение

Из теорем о химических хребтах и трёх тепловых окон следуют три наблюдательных критерия для спектроскопии экзопланет и поиска внеземных сигналов:

1.  **Решёточные шаги фотонов $\bar\lambda^{(m)}$ без $\pi$ на $M$-слое и ИК-реперы в $T$-проекции.** На решётке энергия Ридберга $BE_H = \frac{\alpha_{\mathrm{fs}}}{d-1}\frac{s_0 c}{a_0}$, поэтому радиальный шаг фотона выражается через $a_0$ и $\alpha_{\mathrm{fs}}$ вообще без $\pi$:
    
    $$
    \frac{\bar\lambda_{\mathrm{Ly}}}{a_0} = \frac{2}{\alpha_{\mathrm{fs}}}, \qquad
    \frac{\bar\lambda^{(+1,0,-1)}}{a_0} = \bigl\{N_{\mathrm{HB}},\ (d-1) N_{\mathrm{HB}},\ d_{\mathrm{soft}} N_{\mathrm{HB}}\bigr\} \alpha_{\mathrm{fs}}^{-1} = \bigl\{63,\ 126,\ 441\bigr\} \alpha_{\mathrm{fs}}^{-1}.
    $$
    
    Континуальный множитель $2\pi$ возникает исключительно в лабораторном $T$-проекторе ($\lambda = 2\pi\bar\lambda$, $\lambda_{\mathrm{Ly}} \approx 91{,}127$ нм), давая три реперные длины волн для JWST / LIFE: $\lambda^{(+1)} \approx 2{,}87$ мкм, $\lambda^{(0)} \approx 5{,}74$ мкм, $\lambda^{(-1)} \approx 20{,}1$ мкм. В окне $m = +1$ ($557$–$743$ К) биосигнатура — безводные ИК-полосы $\pi$-сопряжённых колец боразина/бороксола ($\mathrm{B{=}N}$, $\mathrm{B{-}O}$); в окне $m = -1$ ($80$–$106$ К) — неравновесные нитрилы ($\mathrm{HCN}$, $\mathrm{C_2H_3CN}$) при истощении ацетилена и $\mathrm{H_2}$.

2.  **Декаметровые и метровые радиореперы обратной стороны Луны.** Деление сверхтонкой частоты водорода $f_{\mathrm{HI}} \approx 1420{,}406$ МГц на инвариантные делители:
    
    $$
    f_{13} = \frac{f_{\mathrm{HI}}}{N_\varphi} \approx 109{,}26\ \mathrm{МГц}, \qquad
    f_{63} = \frac{f_{\mathrm{HI}}}{N_{\mathrm{HB}}} \approx 22{,}546\ \mathrm{МГц}.
    $$
    
    Канал $f_{63} \approx 22{,}55$ МГц (вместе с $f_{13} \approx 109{,}3$ МГц) — целевой диапазон именно для космических и лунных радиоинтерферометров обратной стороны Луны (`LuSEE-Night`, `FARSIDE`), а не наземных радиотелескопов: метровый и декаметровый диапазоны на Земле отсекаются ионосферой, маскируются галактическим синхротроном и техногенными помехами.

3.  **Инвариантный паспорт разумного наблюдателя в модуляции сигнала.** Независимо от ступени $m \in \{-1, 0, +1\}$ любая биосфера на решётке разделяет последовательность координационных сфер и шаров кубооктаэдра $N_{\mathrm{shell}}(1,2,3) = (12, 42, 92)$, $N_{\mathrm{ball}}(1,2,3) = (13, 55, 147)$, водородный делитель $N_{\mathrm{HB}} = 63$ и эйлеров инвариант $6$-слойной кортикальной колонки $\chi_{\mathrm{2D}} = 41 = \Delta\varphi_{\mathrm{disc}}$ — при масштабировании тактовой частоты кадра $\tau_{\mathrm{frame}}^{(m)} \propto 1/E_{\mathrm{soft}}^{(m)}$ (больцманово окно $k_{\mathrm{B}}T / E_{\mathrm{soft}}^{(m)} \in [1/9, 4/27]$).

Фактор $2\pi$ кольца — [фазовое кольцо $\mathbb{Z}_{512}$](04a-z512-phase-ring.md); порог $41$ тик — [правило Пауля $A_{16}$](11e-a16-pauli-exclusion.md). Значения $N_{\mathrm{HB}} = 63$ и окна $E_{\mathrm{soft}}^{(m)}$ живут в [шаге 24a: водородная связь и окна жизни](../next-steps/24a-hydrogen-bond-and-life-windows.md) (сорт $T$ — вне графа зависимостей), паспорт $N_{\mathrm{shell}}$ — в [шаге про капсиды Каспара–Клуга](../next-steps/caspar-klug-capsid-mismatch.md).

*[DAG]: Directed Acyclic Graph
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
