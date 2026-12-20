# Вывод рациональных вилок для числа pi на ротаторе

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `math` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Рациональные двусторонние вилки для числа pi на ротаторе](../claims/rational-pi-brackets.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`lean/Constructive/RotatorQuadrature.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/Constructive/RotatorQuadrature.lean)

Для единичной окружности при удвоении числа сторон $n = 8, 16, 32$ рациональные приближения синуса и тангенса половинного угла дают $\pi_{\mathrm{in}}(8) = 2$, $\pi_{\mathrm{out}}(8) = 4$, $\pi_{\mathrm{in}}(16) = \frac{14}{5}$, $\pi_{\mathrm{out}}(16) = \frac{10}{3}$, а комбинация $\frac{1}{3}\bigl(4\,\pi_{\mathrm{in}}(16) - \pi_{\mathrm{in}}(8)\bigr) + \dots$ по схеме Гюйгенса–Снеллиуса — $\frac{142}{45}$ со строгим сохранением монотонности $\pi_{\mathrm{in}}(8) < \pi_{\mathrm{in}}(16) < \pi_{\mathrm{in}}(32) < \pi_{\mathrm{out}}(32) < \pi_{\mathrm{out}}(16) < \pi_{\mathrm{out}}(8)$.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
