# Два внутренних регистра занятой ячейки (b = 1) и лестница энергии n_E = floor(|Phi| / 41)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Proposition`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `39/201` · **Язык:** `ru-RU`

## Предпосылки

- [Бинарная занятость ячейки b(x) ∈ {0, 1}](../definitions/binary-occupancy.md)
- [Спинор (сорт M)](../definitions/spinor-m.md)
- [Теорема A8: порог дискретности 41 и мёртвая зона Гейзенберга](11c-a8-heisenberg-deadband-41.md)

## Утверждение

В одиночной [занятой ячейке](../definitions/binary-occupancy.md) ($b = 1$) состояние задаётся двумя связанными внутренними регистрами — $9$-битным фазовым кольцом $\Phi \in \mathbb{Z}_{512}$ и [спинором ($\mathcal{M}$)](../definitions/spinor-m.md) — а энергия возбуждения квантуется дискретной лестницей $E = n_E\,E_0$:

$$
n_E = \left\lfloor \frac{|\Phi|}{\Delta\varphi_{\mathrm{disc}}} \right\rfloor \in \mathbb{Z}_{\ge 0}, \qquad \Delta\varphi_{\mathrm{disc}} = 41.
$$

## Доказательство (`Computational`): [CE-M-04: полное квантование возбуждений по порогу 41 на сорте M](../proofs/16a-floor0-energy-ladder-ne-experimental.md)

*Источник:* [`docs/ru/making-of/vol1-construction/ch14.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol1-construction/ch14.md)

*Критерий фальсификации:* Обнаружение на затворе дискретности устойчивого возбуждения с дробным квантом энергии 0 < n_E < 1 или ненулевого диссипативного сдвига при |Phi| <= 40 тиках.

*Параметры:* параметры `suite: Excitations_full_quantization; |Phi| in [0..256]`

В серии прогонов `Excitations_full_quantization` (suite `carrier`) подтверждены точная отсечка подпороговых флуктуаций при $|\Phi| \le 40$ ($n_E = 0$) и дискретная лестница $n_E = \lfloor |\Phi| / 41 \rfloor \in \mathbb{Z}_{\ge 0}$ при надпороговых сдвигах.

## Доказательство (`Text`): [Текстовое доказательство лестницы энергии n_E в занятой ячейке](../proofs/16a-floor0-energy-ladder-ne-text.md)

*Источник:* [`book/sources/chapters/10-floor0.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/10-floor0.tex)

1.  По [11c](../claims/11c-a8-heisenberg-deadband-41.md) минимальный разрешённый фазовый скачок $\Delta\varphi_{\min} = 1/2$ рад на $512$-тиковом кольце соответствует дискретному порогу $\Delta\varphi_{\mathrm{disc}} = \lfloor 512 / (4\pi) \rfloor = 41$ тик, один скачок которого несёт один первичный квант энергии $E_0$.
2.  Возмущения с $|\Phi| < 41$ дают $n_E = 0$ (подпороговая зона без перехода), а полная энергия события считывается как целое число пороговых квантов $n_E = \lfloor |\Phi| / 41 \rfloor$.
3.  Оба регистра (импульсное кольцо $\mathbb{Z}_{512}$ и внутренняя $\mathrm{SU}(2)$-ориентация спинора) разделяют единый $9$-битный бюджет ячейки и подчиняются запрету Паули ($A_{16}$).

## Следствия

- [Три слоя плотности и минимальный радиус одевания ореола R_dress = dx](16b-floor1-dressing-radius-and-cloud.md)
- [Закон сохранения энергии](21a-conservation-of-energy.md)
- [Закон сохранения момента импульса](21c-conservation-of-angular-momentum.md)
- [Шаг кольца mod 512: факты CL-1 – CL-8](cl-ring-step-eight-facts.md)
- [Ограниченный спектр оператора энергии в 6 квадратах](energy-operator-spectrum-0-to-6-squares.md)
- [Основное состояние занятой ячейки (n_E = 0 при b = 1 и |n| = 1)](floor0-occupied-cell-ground-state.md)
- [Пороговое происхождение правила Борна на 13 фазовых классах вакуума](threshold-born-rule.md)
- [Бозон Хиггса](../entities/higgs.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
