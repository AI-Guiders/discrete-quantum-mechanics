# Вывод куперовского 2e-ротатора на фазовом кольце Z/512Z

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `condensed-matter` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Куперовский 2e-ротатор на фазовом кольце Z/512Z](../claims/cooper-pair-2e-rotator.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`lean/MtCarrier/SuperconductorBioCad.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/SuperconductorBioCad.lean)

1.  **Удвоение заряда и фазы на $\mathbb{Z}/512\mathbb{Z}$:** для одиночного носителя $1e$ калибровочный сдвиг при обходе потока равен $d\varphi \in \mathbb{Z}_{512}$, с периодом $N_{\mathrm{ring}} = 512$ (соответствующим кванту потока $\Phi_0 = h/e$) и минимумом при $d\varphi = 256$. Для связанной куперовской пары заряда $2e$ аргумент кусочно-линейного ротатора удваивается:
    $$C_{2e}(d\varphi) = C(2\,d\varphi \bmod 512), \qquad S_{2e}(d\varphi) = S(2\,d\varphi \bmod 512).$$

2.  **Прямая подстановка в ключевые точки четверти кольца ($Q_\square = 128$, $\Phi_{\mathrm{Pauli}} = 256$):**
    
    - при $d\varphi = 0$: $2 \cdot 0 = 0 \implies C_{2e}(0) = +128,\; S_{2e}(0) = 0$ (начальный максимум);
    - при $d\varphi = 128$ (четверть кольца, $\pi/2$ для $1e$): $2 \cdot 128 = 256 \implies C_{2e}(128) = -128,\; S_{2e}(128) = 0$ (первый деструктивный минимум);
    - при $d\varphi = 256$ (полупериод Паули, $\pi$ для $1e$): $2 \cdot 256 = 512 \equiv 0 \pmod{512} \implies C_{2e}(256) = +128,\; S_{2e}(256) = 0$ (полное конструктивное возрождение).

3.  **Период $h / 2e$:** для произвольного $d\varphi$ выполняется $2(d\varphi + 256) = 2 d\varphi + 512 \equiv 2 d\varphi \pmod{512}$, следовательно, $C_{2e}$ и $S_{2e}$ строго периодичны с периодом $256 = N_{\mathrm{ring}} / 2$ (вдвое меньше периода одиночного электрона). Машинная проверка: `lean/MtCarrier/SuperconductorBioCad.lean`.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
