# Вывод снятия вихревой сингулярности на решётке O_2(3)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `quantum-dynamics` · **Сорт:** `M->T` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Снятие вихревой сингулярности на решётке O_2(3)](../claims/vortex-singularity-regularization.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`docs/ru/making-of/vol2-floors/ch01.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol2-floors/ch01.md)

При сжатии вихря к шагу решётки $\Delta x$ действуют четыре ограничения сорта $\mathcal{M}$:


1.  минимальный радиус одевания ядра $R_{\mathrm{dress}} = \Delta x$ ([16b](../claims/16b-floor1-dressing-radius-and-cloud.md ""));
2.  каузальный предел скорости $|\mathbf{v}| < c_0$ ([08a](../claims/08a-a1-causality.md ""));
3.  потолок плотности $\rho_q \le 4096$ ([11a](../claims/11a-a7-density-ceiling.md ""));
4.  дискретность вихревой трубки $n \in \mathbb{Z}$ ([определение](../definitions/vortex-m.md "")), что исключает сингулярность $|\mathbf{v}| \to \infty$.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
