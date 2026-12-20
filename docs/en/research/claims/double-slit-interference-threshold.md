# Двухщелевая интерференция в пороговом и дифракционном режимах

!!! info "OKF / OSN Passport"
    - **Type:** `Claim` (`Theorem`) · **Domain:** `quantum-dynamics` · **Sort:** `M->T` · **Status:** `stable` · **DAG order:** `183/188` · **Language:** `ru-RU`

## Prerequisites

- [Корпускулярно-волновой дуализм из сдвинутого деления на 512](wave-particle-duality-quotient-remainder.md)
- [Пороговое происхождение правила Борна на 13 фазовых классах вакуума](threshold-born-rule.md)

В двухщелевой конфигурации на решётке $O_2(3) \times \mathbb{Z}/512\mathbb{Z}$ волновой остаток $r(\delta)$ ([корпускулярно-волновой дуализм](wave-particle-duality-quotient-remainder.md "")) свободно интерферирует по двум путям, а пороговый затвор $|\Phi| \ge 41$ ([правило Борна](threshold-born-rule.md "")) порождает два режима отклика детектора:


1.  **Пороговый режим:** каждая щель по отдельности лежит ниже порога срабатывания ($I_1^{\mathrm{th}} = I_2^{\mathrm{th}} = 0$), тогда как их синфазная суперпозиция пересекает порог ($I_{12}^{\mathrm{th}} = 2116 > 0$).
2.  **Надпороговый дифракционный режим:** одиночная щель даёт $I_1^{\mathrm{diff}} = 1849$, синфазный максимум — $I_{12}^{(0)} = 4096 = K_P^2$, а противофазный минимум — $I_{12}^{(\pi)} = 0$.
3.  **Информация о пути:** подпороговый пробник с импульсом $< 41$ тик сохраняет интерференционные полосы, а надпороговый детектор пути гасит интерференционный пик.

## Proof (`Computational`): [CE-M-05: воспроизведение двухщелевой интерференции на сиде VACUUM_BOIL](../proofs/double-slit-interference-threshold-experimental.md)

*Source:* [`docs/ru/making-of/vol1-construction/ch14.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol1-construction/ch14.md)

*Experiment Plan:* [План CE-M-05: проверка расхождений DQM и CQM на границах регистра](../plans/ce-m-05-cqm-boundaries-plan.md)

*Parameters:* seed `VACUUM_BOIL` · parameters `python verify_principles.py --suite qm`

На каноническом $3\mathrm{D}$-сиде `VACUUM_BOIL` (`python verify_principles.py --suite qm`, табл. `exp-ce-m-05`):


-  **Пороговый режим:** $I_1^{\mathrm{th}} = I_2^{\mathrm{th}} = 0$, $I_{12}^{\mathrm{th}} = 2116$ (`PASS`);
-  **Дифракционный режим:** $I_1^{\mathrm{diff}} = 1849$, $I_{12}^{(0)} = 4096$, $I_{12}^{(\pi)} = 0$ (`PASS`);
-  **Пробник пути:** подпороговый пробник ($< 41$ тик) сохраняет полосы, надпороговый детектор пути гасит пик (`PASS`).

## Proof (`Text`): [Вывод двухщелевой интерференции из волнового остатка и порога 41](../proofs/double-slit-interference-threshold-text.md)

*Source:* [`docs/ru/making-of/vol1-construction/ch14.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol1-construction/ch14.md)

1.  Пока разность фаз остаётся в главном интервале $|r(\delta)| \le 256$, возмущение распространяется по рёбрам $O_2(3)$ как безысточниковая волна ([дуализм](../claims/wave-particle-duality-quotient-remainder.md "")) и линейно складывается на экране: $\Psi_{12} = \Psi_1 + \Psi_2$.
2.  При подпороговой амплитуде одной щели ($I_1 = I_2 = 0$ после порогового затвора $41$) удвоенная синфазная амплитуда $\Psi_1 + \Psi_2$ пересекает порог $41$, давая $I_{12}^{\mathrm{th}} = 46^2 = 2116 > 2048$.
3.  В надпороговом режиме с амплитудой щели $43$ имеем $I_1^{\mathrm{diff}} = 43^2 = 1849$, при синфазном сложении (до потолка $K_P = 64$) $I_{12}^{(0)} = 64^2 = 4096$, при противофазном — $\Psi_1 - \Psi_2 = 0 \implies I_{12}^{(\pi)} = 0$.
4.  Пробник с импульсом $< 41$ тик обнуляется мёртвой зоной затвора ([11c](../claims/11c-a8-heisenberg-deadband-41.md "")) и не разрушает когерентность, тогда как срабатывание детектора пути в одной щели сбрасывает фазу и уничтожает интерференцию.

## Dependents

- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[CQM]: Continuous Quantum Mechanics
*[DAG]: Directed Acyclic Graph
*[DQM]: Discrete Quantum Mechanics
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
