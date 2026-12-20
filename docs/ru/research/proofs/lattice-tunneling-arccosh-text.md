# Вывод регулярного решёточного туннелирования

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `quantum-dynamics` · **Сорт:** `M->T` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Регулярное решёточное туннелирование cosh(kappa_tun * h_L) - 1 = u](../claims/lattice-tunneling-arccosh.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`docs/ru/making-of/vol1-construction/ch14.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol1-construction/ch14.md)

Из решёточного уравнения дисперсии $\cosh(\kappa_{\mathrm{tun}} h_L) - 1 = u$ имеем $\kappa_{\mathrm{tun}} h_L = \operatorname{arccosh}(1 + u)$ (см. [решение задачи об асимптотиках туннелирования](../solutions/lattice-tunneling-asymptotics-text.md "")): при $u \ll 1$ разложение даёт $\kappa_{\mathrm{tun}} h_L \simeq \sqrt{2u}$ (ВКБ), а при $u \gg 1$ — $\kappa_{\mathrm{tun}} h_L \simeq \ln(2u)$ и $\tau^N \simeq (2u)^{-2N}$.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[ВКБ]: Приближение Вентцеля–Крамерса–Бриллюэна
