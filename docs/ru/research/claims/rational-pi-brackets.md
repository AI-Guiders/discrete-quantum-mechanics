# Рациональные двусторонние вилки для числа pi на ротаторе

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `math` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `128/147` · **Язык:** `ru-RU`

## Предпосылки

- [Дискретный ротатор на кольце Z_4Q и целочисленные полярные координаты](../definitions/polar-rotator-zq.md)
- [Матрица инцидентности и кубатура Симпсона на оболочке O_2(d)](26f-simpson-cubature-on-o2d.md)

Последовательность периметров вписанных $\pi_{\mathrm{in}}(n)$ и описанных $\pi_{\mathrm{out}}(n)$ $n$-угольников на окружности с удвоением числа сторон ($n = 8, 16, 32$) образует строгую монотонную цепь рациональных оценок:


$$
\pi_{\mathrm{in}}(8) = 2 < \pi_{\mathrm{in}}(16) = \frac{14}{5} < \pi_{\mathrm{in}}(32) < \pi_{\mathrm{out}}(32) < \pi_{\mathrm{out}}(16) = \frac{10}{3} < \pi_{\mathrm{out}}(8) = 4,
$$


а интерполяция Гюйгенса–Снеллиуса на $n = 16$ даёт рациональное приближение $\pi_{\mathrm{HS}}(16) = \frac{142}{45} \approx 3{,}1556$.

## Доказательство (`Machine`): [Формальная верификация рациональных вилок для pi в Lean 4](../proofs/rational-pi-brackets-lean4.md)

*Lean 4:* [`lean/Constructive/RotatorQuadrature.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/Constructive/RotatorQuadrature.lean) · `thm3_continuum_integration_from_cuboctahedron_archimedes_layers`

## Доказательство (`Text`): [Вывод рациональных вилок для числа pi на ротаторе](../proofs/rational-pi-brackets-text.md)

*Lean 4:* [`lean/Constructive/RotatorQuadrature.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/Constructive/RotatorQuadrature.lean)

Для единичной окружности при удвоении числа сторон $n = 8, 16, 32$ рациональные приближения синуса и тангенса половинного угла дают $\pi_{\mathrm{in}}(8) = 2$, $\pi_{\mathrm{out}}(8) = 4$, $\pi_{\mathrm{in}}(16) = \frac{14}{5}$, $\pi_{\mathrm{out}}(16) = \frac{10}{3}$, а комбинация $\frac{1}{3}\bigl(4\,\pi_{\mathrm{in}}(16) - \pi_{\mathrm{in}}(8)\bigr) + \dots$ по схеме Гюйгенса–Снеллиуса — $\frac{142}{45}$ со строгим сохранением монотонности $\pi_{\mathrm{in}}(8) < \pi_{\mathrm{in}}(16) < \pi_{\mathrm{in}}(32) < \pi_{\mathrm{out}}(32) < \pi_{\mathrm{out}}(16) < \pi_{\mathrm{out}}(8)$.

*[DAG]: Ориентированный ациклический граф
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
