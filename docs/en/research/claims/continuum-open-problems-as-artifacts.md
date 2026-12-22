# 11.13B: континуальные сингулярности и критерии при конечном шаге dh > 0

!!! info "OKF / OSN Passport"
    - **Type:** `Claim` (`Proposition`) · **Domain:** `quantum-dynamics` · **Sort:** `M` · **Status:** `stable` · **DAG order:** `96/187` · **Language:** `ru-RU`
    - **File:** [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

## Prerequisites

- [Теорема A1: каузальность одношаговой эволюции на O_2(3)](08a-a1-causality.md)
- [Теорема A7: потолок плотности четверть-диска rho_q <= 4096](11a-a7-density-ceiling.md)
- [Следствие: мощность фазовой группы N_ring = 512 (Z/512Z)](04a-z512-phase-ring.md)
- [Происхождение континуального анализа из биномиального окна прибора (11.13A)](continuum-emergence-from-z.md)

## Утверждение

Сопоставление дискретного носителя $M$ ($dh > 0$, $dt > 0$, $K_P = 64$, $\Delta\varphi_{\mathrm{disc}} = 41$) с классическими проблемами континуальных уравнений даёт три проверяемых утверждения о том, какой член расходится при идеализации $dh \to 0$, $K_P \to \infty$:

1.  **Инвариант предельной завихренности $\omega_{\max} \cdot dh = c_0$ и граница применимости Навье–Стокса.** В силу светового конуса $|\mathbf{v}| \le c_0 = dh/dt$ (A1) и потолка четверть-диска $\rho_q = \mu_0^2 + \mu_1^2 \le K_P^2 = 4096$ (A7):
    
    $$
    \omega_{\max} \cdot dh = c_0 \iff |\operatorname{curl}_{\mathrm{disc}} \mathbf{v}| \le \omega_{\max} = \frac{c_0}{dh}, \quad \rho(x,t) = \frac{\mu_0^2 + \mu_1^2}{K_P^2} \le 1 .
    $$
    
    В пределе $dh \to 0$ при фиксированном $c_0$ верхняя грань завихренности расходится как $1/dh$ — это потенциальный вихревой взрыв континуального уравнения. Навье–Стокс верен только там, где масштаб Колмогорова $\ell_\nu = (\nu^3/\varepsilon)^{1/4} \gg dh$; при $\ell_\nu \sim dh$ траектория модели обязана систематически расходиться с ним из-за насыщения циркуляции противофазным порогом $\Phi_{\mathrm{Pauli}} = 256$ тиков и потолка $\rho_q \le 4096$.

2.  **Калибровочный сектор: точность кограницы, комбинаторные размерности и щель массы.**
    
    - *Топологическая нейтральность:* $\sum_{f \in 8\triangle \cup 6\square} n_f \equiv 0$ — прямое следствие точности $B_f = (d_1 A)_f = 512\,n_f$: уединённый поток через одну грань запрещён, допустимы диполь $(+1,-1)$ и трёхгранный угол $(+1,+1,-2)$.
    - *Совпадение с Стандартной моделью:* $1_{\mathrm{core}} = 1 = \dim U(1)$, $|\square|/2 = 3 = \dim \mathfrak{su}(2)$, $|\triangle| = 8 = \dim \mathfrak{su}(3)$ (без отождествления абелевой кограницы с неабелевым коммутатором).
    - *Щель массы:* порог ворот $\Delta\varphi_{\mathrm{disc}} = 41$ тик и квант плакета $512$ тиков дают $\Delta E_{\mathrm{cut}} = \Delta\varphi_{\mathrm{disc}}/dt$; в пределе $N \to \infty$ щель, привязанная к $dt^{-1}$ без бегущей связи, расходится или обращается в нуль. Континуальную щель массы переживает только масштаб $\Lambda$ от размерной трансмутации:
    
    $$
    \frac{\partial g_{\mathrm{eff}}(N)}{\partial \ln N} \ne 0 \;\Longrightarrow\; \Lambda_{\mathrm{phys}} = \frac{1}{N\,dh} \exp\Bigl(-\int^{g_{\mathrm{eff}}(N)} \frac{dg}{\beta(g)}\Bigr) > 0;
    $$
    
    при $\partial g_{\mathrm{eff}} / \partial \ln N \equiv 0$ вывод континуальной щели Янга–Миллса несостоятелен по построению.

3.  **Устранение гравитационной сингулярности $g_{00} \to 0$ потолком $K_P = 64$.** Знаменатель ворот $D(x) = \zeta_{\mathrm{real}}(x) + \mu^2(x) + K_P$ на вакуумном дне звезды $N_{12}$: $D_{\mathrm{vac}} = 12 + 1 + 64 = 77$; потолок $\mu \le K_P = 64$ держит $77 \le D(x) \le D_{\max} = 13 \times 4096 + 64 = 53312$, откуда
    
    $$
    g_{00}(x) \ge \Bigl(\frac{77}{53312}\Bigr)^2 \approx 2{,}086 \times 10^{-6} > 0 .
    $$
    
    Выведены только скалярная оптическая компонента $g_{00} = n^{-2}$ и закон реберного преломления; полное дискретное действие Эйнштейна–Гильберта–Редже и уравнения $G_{\mu\nu} = (8\pi G/c^4) T_{\mu\nu}$ из динамики $g$ не выполнены и остаются открытыми.

Посылки: световой конус — [A1 causality](08a-a1-causality.md), потолок — [A7 density ceiling](11a-a7-density-ceiling.md), пороги $256/41$ — [фазовое кольцо $\mathbb{Z}_{512}$](04a-z512-phase-ring.md), константы $dh$, $K_P$ — [происхождение континуального анализа](continuum-emergence-from-z.md).

*[DAG]: Directed Acyclic Graph
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
