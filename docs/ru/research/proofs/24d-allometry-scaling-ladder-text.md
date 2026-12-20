# Вывод аллометрической лестницы (k - 1)/k для k = 3, 4, 5

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `biology` · **Сорт:** `M->T` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Аллометрическая лестница (k - 1)/k для режимов метаболизма](../claims/24d-allometry-scaling-ladder.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`lean/MtCarrier/PlanetogenesisAllometry.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/PlanetogenesisAllometry.lean)

В трёхмерном кластере $O_2(3)$ ([17a](../claims/17a-c13-clique-atlas-k4-k5.md "")) естественными числами каналов переноса выступают пространственная размерность $d = 3$, внутреннее ветвление квадратной грани $d_{\mathrm{in}}(\square) = 4$ и внешнее рёберное ветвление $d_{\mathrm{out}}(E) = 5$.


Для $k$-канальной транспортной сети доля активных несопряжённых потоков, задающая показатель масштабирования $B \propto M^{(k - 1)/k}$, при $k \in \{3, 4, 5\}$ принимает значения:


$$
\frac{3 - 1}{3} = \frac{2}{3}, \qquad
\frac{4 - 1}{4} = \frac{3}{4}, \qquad
\frac{5 - 1}{5} = \frac{4}{5}.
$$

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
