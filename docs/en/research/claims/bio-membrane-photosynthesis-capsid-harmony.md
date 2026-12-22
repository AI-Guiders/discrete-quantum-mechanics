# Мембранные потенциалы, окна фотосинтеза и капсиды 10T+2 трёх миров

!!! info "OKF / OSN Passport"
    - **Type:** `Claim` (`Theorem`) · **Domain:** `biology` · **Sort:** `M` · **Status:** `stable` · **DAG order:** `84/181` · **Language:** `ru-RU`
    - **File:** [`book/sources/volumes/vol-biology-body.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/volumes/vol-biology-body.tex)

## Prerequisites

- [Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](../definitions/cuboctahedron-o2-3.md)

## Утверждение

На решётке кубооктаэдра ($d = 3$, $d_{\mathrm{in}}(\square) = 4$, $d_{\mathrm{out}}(E,V) = (5,7)$, $|\square| = 6$, $|\triangle| = 8$, координационное число $12$, $N_\varphi = 13$, $s_0 = 1/2$, $V_{\mathrm{soft}}^{(m)} := E_{\mathrm{soft}}^{(m)}/e \approx \{61{,}70,\ 215{,}96,\ 431{,}93\}$ мВ) выполняются три универсальных биофизических закона:

1.  **Порог пробоя мембраны, потенциал покоя и амплитуда спайка в трёх мирах.** При тепловом потенциале гомеостаза $V_T^{(m)} = \frac{10}{81} V_{\mathrm{soft}}^{(m)}$ и антипорте $3{:}2$ глубина градиента $\frac{d^3}{12 - 2} = \frac{27}{10} = 2{,}7$ тепловых единиц Нернста даёт:
    
    $$
    \begin{aligned}
    V_{\mathrm{rest}}^{(m)} &= -\frac{V_{\mathrm{soft}}^{(m)}}{d} \approx \{-20{,}6,\ -72{,}0,\ -144{,}0\}\ \mathrm{мВ},\\
    V_{\mathrm{peak}}^{(m)} &= +\frac{V_{\mathrm{soft}}^{(m)}}{|\square|} \approx \{+10{,}3,\ +36{,}0,\ +72{,}0\}\ \mathrm{мВ},\\
    \Delta V_{\mathrm{spike}}^{(m)} &= s_0 V_{\mathrm{soft}}^{(m)} \approx \{30{,}9,\ 108{,}0,\ 216{,}0\}\ \mathrm{мВ}
    \end{aligned}
    $$
    
    (на Земле: $V_{\mathrm{rest}} \approx -72$ мВ, $V_{\mathrm{peak}} \approx +36$ мВ, $\Delta V_{\mathrm{spike}} \approx 108$ мВ). Амплитуда спайка вдвое ниже порога электропорации $V_{\mathrm{soft}}^{(m)}$.

2.  **Универсальное спектральное окно фотосинтеза $[\lambda_{13}^{(m)}, \lambda_8^{(m)}] = [\frac{1}{13}, \frac{1}{8}] \lambda_{\mathrm{soft}}^{(m)}$ в трёх мирах** — от красного края ($8 E_{\mathrm{soft}}$) до кванта когерентного возбуждения $13$-узлового ядра хромофора (пик Соре):
    
    $$
    [\lambda_{13}^{(m)}, \lambda_8^{(m)}] =
    \begin{cases}
    [1{,}55,\ 2{,}51]\ \mathrm{мкм}, & m = -1\ (\text{Титан: ИК-окна смога}),\\
    [441{,}6,\ 717{,}6]\ \mathrm{нм}, & m = 0\ (\text{Земля: пик Соре } 440\ \mathrm{нм}, \text{ край } P_{700}),\\
    [220{,}8,\ 358{,}8]\ \mathrm{нм}, & m = +1\ (\text{Венера: УФ-поглотитель } 220\text{--}360\ \mathrm{нм}).
    \end{cases}
    $$
    
    В венерианском окне целые ступени $q \in \{8, 9, 10, 12, 13\} E_{\mathrm{soft}}^{(+1)}$ дают полосы $\{358{,}8,\ 318{,}9,\ 287{,}1,\ 239{,}2,\ 220{,}8\}$ нм — тонкую структуру УФ-поглотителя (комплексы $\mathrm{Fe{-}S}$ $360$ нм, $\mathrm{S_2O_2}/\mathrm{S_3}$ $320$ нм, $\mathrm{SO_2}/\mathrm{S_8}$ $287$ нм, край гетероциклического ядра $221$ нм).

3.  **Тождество координационных сфер кубооктаэдра и икосаэдрических капсидов Каспара–Клуга, цилиндр микротрубочки $N_\varphi = 13$.** Сворачивание гексагонального листа $\{111\}$ в замкнутую сферу фиксирует ровно $12$ пятиугольных пентамеров, а число триангуляции $T(h,k) = h^2 + hk + k^2$ задаёт:
    
    $$
    N_{\mathrm{capsomers}}(T) = (12 - 2) T + 2 = 10T + 2, \qquad
    N_{\mathrm{shell}}(n) = 10n^2 + 2 \in \{12,\ 42,\ 92,\ 162,\ 252\}
    $$
    
    (парвовирусы $12$, гепатит B $42$, HSV-1 $162$, аденовирус $252$; при $T = 7$: $72$ капсомера фагов $\lambda$, HK97 и папилломавируса HPV). Цилиндрическое сворачивание тубулина без суперскручивания замыкается ровно на $N_\varphi = 1 + 12 = 13$ протофиламентах со швом сдвига в $3$ мономера.

Инварианты оболочки — [кубооктаэдр $O_2(3)$](../definitions/cuboctahedron-o2-3.md); $E_{\mathrm{soft}}^{(m)}$ и $N_{\mathrm{HB}}$ — [шаг 24a: водородная связь и окна жизни](../next-steps/24a-hydrogen-bond-and-life-windows.md), капсидные тождества — [шаг Каспара–Клуга](../next-steps/caspar-klug-capsid-mismatch.md) и [хроматин/нуклеосома 147](../next-steps/chromatin-nucleosome-ball-147.md) (сорт $T$ — текстом, не через `depends_on`).

*[DAG]: Directed Acyclic Graph
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
