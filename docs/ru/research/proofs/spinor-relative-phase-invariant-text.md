# Текстовое доказательство инварианта относительной спинорной фазы Δφ

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Инвариант относительной спинорной фазы Δφ = φ₁ − φ₀ и заморозка срабатываний Паули](../claims/spinor-relative-phase-invariant.md)
    - **Вид доказательства:** `Text`

1.  По определению прямого шага Верле (`dqm_verlet_step`, `polar_step_core`):
    $$p_0' = 2 p_0 - q_0 + g, \qquad p_1' = 2 p_1 - q_1 + g, \qquad q_0' = p_0, \qquad q_1' = p_1.$$

2.  Вычитая первое уравнение из второго, получаем точное сокращение нелинейного импульса $g$:
    $$p_1' - p_0' = 2(p_1 - p_0) - (q_1 - q_0) \implies \Delta\varphi' = 2\,\Delta\varphi - \Delta\varphi_{\mathrm{past}}.$$

3.  Для относительной скорости $v = \Delta\varphi - \Delta\varphi_{\mathrm{past}}$:
    $$v' = \Delta\varphi' - \Delta\varphi = (2\Delta\varphi - \Delta\varphi_{\mathrm{past}}) - \Delta\varphi = \Delta\varphi - \Delta\varphi_{\mathrm{past}} = v.$$

4.  Индукцией по числу тактов $t$ получаем замкнутый закон $\Delta\varphi(t) = \Delta\varphi(0) + t \cdot v_0$ в $\mathbb{Z}$, а после взятия остатка — $\Delta\varphi(t) \equiv \Delta\varphi(0) + t \cdot v_0 \pmod{512}$.

5.  При $v_0 = 0$ (в частности при инициализации `past = curr`) имеем $\Delta\varphi(t) = \Delta\varphi(0)$ при любом $t$. Так как амплитуды $\mu_0, \mu_1$ не изменяются шагом Верле, любой предикат Паули, зависящий только от $(\mu_0, \mu_1, \Delta\varphi)$, строго инвариантен на всех тактах.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
