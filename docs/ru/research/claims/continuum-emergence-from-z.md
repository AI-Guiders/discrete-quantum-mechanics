# Происхождение континуального анализа из биномиального окна прибора (11.13A)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `91/181` · **Язык:** `ru-RU`
    - **Файл:** [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

## Предпосылки

- [Обратимость и двухтактовость локальной эволюции](02c-reversible-two-step-evolution.md)
- [Следствие: мощность фазовой группы N_ring = 512 (Z/512Z)](04a-z512-phase-ring.md)
- [Теорема A7: потолок плотности четверть-диска rho_q <= 4096](11a-a7-density-ceiling.md)

## Утверждение

Пусть $\Psi^t = g^t(\mathrm{IV}(3))$ — целочисленная траектория на решётке кубооктаэдра ($d=3$), а $\mathcal{B}_N$ — оператор мягкого чтения прибора по окну из $N \gg 1$ шагов решётки с биномиальными весами путей $w_N(k) = 2^{-2N}\binom{2N}{N+k}$. Тогда:

1.  **Происхождение непрерывности, производных $\partial_\mu$ и констант $\pi$, $e$, $\hbar$ (скорость сходимости $O(N^{-1})$):** относительный вес сдвига внутри окна $\frac{w_N(k+1)-w_N(k)}{w_N(k)} = -\frac{2x}{N\,dh^2}\,dh + O(N^{-1})$ переводит кограничный оператор $d_0$ в градиент $\nabla$, огибающую $w_N$ — в гауссиан $(1/\sqrt{\pi N}) e^{-k^2/N}$, а плотность возврата петель $\pi_N = \frac{1}{N}\bigl(2^{2N}/\binom{2N}{N}\bigr)^2$ — в $\pi$:
    
    $$
    \pi_N = \pi\Bigl(1 + \frac{1}{4N} + O(N^{-2})\Bigr)
    $$
    
    (при $N = 10$: $\pi_{10} \approx 3{,}2204$ против $\pi(1 + 1/40) \approx 3{,}2201$). Кусочно-линейный $L^1$-ромб $|C(A)| + |S(A)| \equiv Q_\square$ переходит в гладкую $L^2$-окружность, а полный оборот кольца $h = 512\,s_0$ — в $\hbar = h / 2\pi$. Непрерывность пространства-времени есть свойство апертуры прибора $\mathcal{B}_N$ с поправкой $O(N^{-1})$, а не носителя $M$.

2.  **Длинноволновые уравнения:** $\mathcal{B}_N$ к ортогональному расщеплению голономии переводит нечётную часть в уравнение непрерывности $\partial_t \rho + \operatorname{div}(\rho \mathbf{v}) = 0$, чётный дефицит — в уравнение фазы Маделунга–Шрёдингера и уравнение импульса с решёточной вязкостью $\nu_{\mathrm{CA}} = \kappa^2 dh^2 / dt$; евклидово деление $(d_0\varphi)_{xy} = 512\,k_{xy} + A_{xy}$ — в решёточную связность $A_\mu$ и плакетную напряжённость $B_f = (d_1 A)_f = 512\,n_f$ с тождеством Бьянки $d_2 B \equiv 0$; знаменатель ворот $D(x) = \zeta_{\mathrm{real}}(x) + \mu^2(x) + K_P$ и реберное преломление — в оптическую метрику с показателем преломления $n(x) = D(x)/D_{\mathrm{vac}} \ge 1$ и $g_{00}(x) = n(x)^{-2}$.

3.  **Единая замкнутая формула результата измерения $\mathcal{M}(x,t,N)$ при любом конечном окне $N \ge 1$:** оператор макроприбора $(\mathcal{B}_N F)(x) = \sum_y W_N(x-y) F(y)$ с рациональными весами $W_N(z) = 12^{-2N} \#\{\gamma \in O_2^{2N} : \sum \gamma_j = z\}$ линеен и трансляционно-инвариантен на решётке Браве $D_3$ и **точно коммутирует** с кограницами $d_0, d_1, d_2$ и разностью $\Delta_t$ при любом конечном разрешении $N \ge 1$ (ещё до предела $N \to \infty$). Подстановка замкнутой квадратуры траектории и закона движения вихревых плакетов задаёт результат измерения конечной суммой по световому конусу $\|y\| \le 6 + t$ во всех четырёх каналах оболочки $1_{\mathrm{core}} \oplus 6\square \oplus 8\triangle$:
    
    $$
    \begin{aligned}
    U(1)\colon\;\; &B_f^{(N)} = 512 \sum_{\|y\| \le 6+t} W_N(x-y)\, n_f(y,t), \quad \Delta_t B_f^{(N)} + (d_1 E^{(N)})_f \equiv 0, \quad \hat M(3) = 1 + 12\cdot 8 = 97;\\
    SU(2)\colon\;\; &J_{\mathrm{chir}}^{(N)} = \sum_{\|y\| \le 6+t} W_N(x-y)\,(\Phi_+ + \Phi_-), \quad \dim \mathfrak{su}(2) = |\square|/2 = 3;\\
    SU(3)\colon\;\; &\operatorname{div}_{\mathrm{cube}} B^{(N)} = 512 \sum_{\|y\| \le 6+t} W_N(x-y)\, \operatorname{div}_{\mathrm{cube}} n_f \equiv 0, \quad \dim \mathfrak{su}(3) = |\triangle| = 8;\\
    g_{00}\colon\;\; &g_{00}^{(N)} = \Bigl(D_{\mathrm{vac}} \Big/ \sum_y W_N(x-y)\, D(y,t)\Bigr)^{2} > 0 \quad (D \ge 8192).
    \end{aligned}
    $$

Оператор $\mathcal{B}_N$ — [измерение $\mathcal{B}_N$](../operators/measurement-operator-bn.md), его окно — [осреднение с биномиальным ядром](../definitions/soft-readout-binomial-kernel.md); потолок $K_P$ в знаменателе ворот — [модуль упругости $K_P$](../definitions/planck-pressure-modulus-kp.md).

## Следствия

- [11.13B: континуальные сингулярности и критерии при конечном шаге dh > 0](continuum-open-problems-as-artifacts.md)

*[DAG]: Ориентированный ациклический граф
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
