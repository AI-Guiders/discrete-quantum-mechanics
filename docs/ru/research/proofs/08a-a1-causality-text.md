# Текстовое доказательство каузальности A1 на O_2(3)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Теорема A1: каузальность одношаговой эволюции на O_2(3)](../claims/08a-a1-causality.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

1.  **Область локальной зависимости:** по [02c](../claims/02c-reversible-two-step-evolution.md "") у системы нет внешней памяти, а по [05](../claims/05-nearest-edge-step.md "") за один такт $\Delta t = 1$ переход возможен лишь вдоль рёбер $O_2(3)$ ([определение](../definitions/cuboctahedron-o2-3.md "")). Поэтому состояние узла $x$ на шаге $t + 1$ является функцией исключительно значений на $13$-узловом ядре $B_1(x) = \{x\} \cup (x + O_2(3))$:
   
       $$
       s_{t+1}(x) = g_{\mathrm{loc}}\bigl(s_t|_{B_1(x)}\bigr).
       $$
2.  **Совпадение $B_1(x)$ с единичным шаром метрики $d_{\mathrm{FCC}}$:** пусть $\Delta = z - x = (\Delta_1, \Delta_2, \Delta_3) \in \Lambda_{\mathrm{FCC}}$ (вектор ГЦК-решётки: $\Delta_i \in \mathbb{Z}$, $\Delta_1 + \Delta_2 + \Delta_3 \equiv 0 \pmod 2$). Рассмотрим функцию
   
       $$
       d_{\mathrm{FCC}}(x, z) := \max\!\left(\|\Delta\|_\infty,\; \frac{1}{2}\|\Delta\|_1\right).
       $$
   
   -  Если $z \in B_1(x)$, то либо $\Delta = (0,0,0)$ ($d_{\mathrm{FCC}}(x, z) = 0$), либо $\Delta \in O_2(3)$ (перестановки $(\pm 1, \pm 1, 0)$), для которых $\|\Delta\|_\infty = 1$ и $\frac{1}{2}\|\Delta\|_1 = 1$, то есть $d_{\mathrm{FCC}}(x, z) \le 1$.
   -  Обратно, если $d_{\mathrm{FCC}}(x, z) \le 1$, то $|\Delta_i| \le 1$ и $|\Delta_1| + |\Delta_2| + |\Delta_3| \le 2$. Поскольку сумма $\Delta_1 + \Delta_2 + \Delta_3$ чётна, число ненулевых координат $\Delta$ равно либо $0$ ($z = x$), либо $2$ ($z - x \in O_2(3)$). Таким образом, $z \in B_1(x) \iff d_{\mathrm{FCC}}(x, z) \le 1$.
3.  **Неравенство треугольника для $d_{\mathrm{FCC}}$:** так как $\|\cdot\|_\infty$ и $\frac{1}{2}\|\cdot\|_1$ — нормы на $\mathbb{R}^3$, максимум двух норм удовлетворяет неравенству треугольника:
   
       $$
       d_{\mathrm{FCC}}(y, x) \le d_{\mathrm{FCC}}(y, z) + d_{\mathrm{FCC}}(z, x).
       $$
4.  **Индукция по числу тактов $t \ge 0$:** пусть в момент $t = 0$ возмущение (изменение начального состояния) сосредоточено в узле $y$. Покажем, что при $t \ge 0$ оно может повлиять на $s_t(x)$ только при $d_{\mathrm{FCC}}(y, x) \le t$:
   
   -  *База ($t = 0$):* изменение в $y$ влияет только на $s_0(y)$, где $d_{\mathrm{FCC}}(y, y) = 0 \le 0$.
   -  *Шаг индукции ($t \to t + 1$):* по предположению индукции к такту $t$ возмущение из $y$ затрагивает лишь узлы $z$ с $d_{\mathrm{FCC}}(y, z) \le t$. По пунктам 1–2 величина $s_{t+1}(x) = g_{\mathrm{loc}}(s_t|_{B_1(x)})$ зависит только от узлов $z$ с $d_{\mathrm{FCC}}(z, x) \le 1$. Значит, изменение $s_0(y)$ может повлиять на $s_{t+1}(x)$ лишь при наличии такого $z$, что $d_{\mathrm{FCC}}(y, z) \le t$ и $d_{\mathrm{FCC}}(z, x) \le 1$, откуда по неравенству треугольника $d_{\mathrm{FCC}}(y, x) \le t + 1$.


Следовательно, при $d_{\mathrm{FCC}}(y, x) > t$ изменение в $y$ вносит тождественно нулевой вклад в $s_t(x)$, что задаёт [световой конус](../definitions/light-cone-m.md "") с предельной скоростью $c_0 = 1\text{ ребро/такт}$.

*[FCC]: Гранецентрированная кубическая решётка (Face-Centered Cubic)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[ГЦК]: Гранецентрированная кубическая решётка
