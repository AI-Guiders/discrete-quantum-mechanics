# Вывод несингулярного паулиевского ядра чёрной дыры

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `cosmology` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Несингулярное паулиевское ядро чёрной дыры и фактор сжатия 833](../claims/nonsingular-pauli-black-hole-core.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`lean/MtCarrier/NuclearShells.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/NuclearShells.lean)

При максимальной амплитуде $\mu = K_P = 64$ ($\mu^2 = 4096$) и $12$ соседях кубооктаэдра $O_2(3)$:


1.  на полуобороте Паули $\Delta\varphi = 256$ имеем $C(256) = -128$, сырая сумма отрицательна, и обрезка $\max(\cdot, \varepsilon(3))$ фиксирует $D_{\mathrm{shell}}(64, 256) = \varepsilon(3) = 8192 > 0$;
2.  при нулевом сдвиге $\Delta\varphi = 0$ имеем $C(0) = +128$, откуда $D_{\mathrm{shell}}(64, 0) = 8192 + 128 \cdot 4096 + 12 \cdot 128 \cdot 4096 = 8192 \cdot (1 + 64 + 768) = 8192 \cdot 833$, что даёт отношение $833 = 49 \cdot 17$.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
