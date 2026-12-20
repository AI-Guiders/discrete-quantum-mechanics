# Вывод корпускулярно-волнового дуализма из сдвинутого деления на 512

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Корпускулярно-волновой дуализм из сдвинутого деления на 512](../claims/wave-particle-duality-quotient-remainder.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`lean/MtCarrier/HolonomyMaxwell.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/HolonomyMaxwell.lean)

Для сдвинутого евклидова деления $q(\delta) = \lfloor (\delta + 255) / 512 \rfloor$ и $r(\delta) = \delta - 512\,q(\delta)$:


1.  при $\delta \in (-256, 256]$ имеем $q(\delta) = 0$ и $r(\delta) = \delta$ (чисто волновой режим без переброса ветви);
2.  при $\delta > 256$ имеем $q(\delta) = +1$ и $r(\delta) = \delta - 512 \in (-256, 0]$;
3.  при $\delta \le -256$ имеем $q(\delta) = -1$ и $r(\delta) = \delta + 512 \in (0, 256]$.


Сумма по контуру $\sum_{e \in \partial f} r(\delta_e) = -512 \sum_{e \in \partial f} q(\delta_e) = 512\,n_f$ ([12a](../claims/12a-a10-flux-quantization.md "")) связывает волновую циркуляцию с целым корпускулярным квантом потока.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
