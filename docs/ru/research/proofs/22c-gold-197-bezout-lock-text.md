# Проверка тождеств Безу для золота 197_79 Au_118 на Z_512

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `chemistry` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Следствие: фиксация изотопа золота 197_79 Au_118 тождествами Безу на Z_512](../claims/22c-gold-197-bezout-lock.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`book/sources/chapters/course/05-stage5-chemistry.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/course/05-stage5-chemistry.tex)

Поскольку $\gcd(13, 512) = 1$ и $\gcd(97, 512) = 1$ ($N_\varphi = 13$ из [17a](../claims/17a-c13-clique-atlas-k4-k5.md ""), $\hat M = 97$ из [15a](../claims/15a-coulomb-force-channels-m97.md ""), $N_{\mathrm{ring}} = 512$ из [04a](../claims/04a-z512-phase-ring.md "")), линейные диофантовы уравнения Безу на кольце $\mathbb{Z}_{512}$ разрешимы однозначно по модулю $512$.


Прямая подстановка проверяет оба тождества:


$$
197 \cdot 13 - 5 \cdot 512 = 2561 - 2560 = 1, \qquad
417 \cdot 97 - 79 \cdot 512 = 40\,449 - 40\,448 = 1.
$$


Разность массового числа $A = 197$ и заряда $Z = 79$ даёт число нейтронов $N = 197 - 79 = 118 = 128 - 10 = Q_\square - Z(\mathrm{Ne})$.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
