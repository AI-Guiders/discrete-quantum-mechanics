# Натяжение цветовой струны и масштаб конфайнмента Lambda_QCD

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M->T` · **Статус:** `stable` · **Порядок в DAG:** `167/202` · **Язык:** `ru-RU`

## Предпосылки

- [Кликовый атлас 13-узлового ядра C_13 и отсутствие 5-клик (K_{>=5} = 0)](17a-c13-clique-atlas-k4-k5.md)
- [Ступени масс протона и электрона и инфракрасная кулоновская лестница](proton-and-electron-mass-ladder.md)

На $3$-вершинной барионной клике $K_3$ натяжение цветовой струны и масштаб конфайнмента $\Lambda_{\mathrm{QCD}}$ выражаются через массу протона $m_p$ и ранги каналов кубооктаэдра $d_{\mathrm{out}}(V) = 5$, $d_{\mathrm{in}}(\square) = 4$:

$$
\sqrt{\sigma_{\mathrm{string}}} = \frac{m_p}{\sqrt{d_{\mathrm{out}}(V)}} = \frac{m_p}{\sqrt{5}} \approx 419{,}61\text{ МэВ}, \qquad
\Lambda_{\mathrm{QCD}} = \frac{\hbar c}{r_p} = \frac{m_p}{d_{\mathrm{in}}(\square)} = \frac{m_p}{4} \approx 234{,}6\text{ МэВ}.
$$

## Доказательство (`Text`): [Вывод натяжения цветовой струны и Lambda_QCD](../proofs/qcd-string-tension-and-lambda-qcd-text.md)

*Источник:* [`docs/ru/making-of/vol1-construction/ch10.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol1-construction/ch10.md)

В барионном треугольнике $K_3$ распределение энергии протона $m_p$ ([лестница масс](../claims/proton-and-electron-mass-ladder.md)) по $d_{\mathrm{out}}(V) = 5$ внешним рёберным каналам даёт натяжение струны $\sqrt{\sigma_{\mathrm{string}}} = m_p / \sqrt{5} \approx 419{,}61\text{ МэВ}$ (решёточная КХД: $\approx 420\text{ МэВ}$), а по $d_{\mathrm{in}}(\square) = 4$ внутренним каналам квадратной грани — радиус протона $r_p = 4\hbar c / m_p$, откуда $\Lambda_{\mathrm{QCD}} = m_p / 4 \approx 234{,}6\text{ МэВ}$.

## Следствия

- [Протон](../entities/proton.md)
- [Механизм переброса фазовой ветви на O_2(3) при касании барионных клик K_3 и сверка с бенчмарком КХД-инстантонов ATLAS](../next-steps/qcd-instanton-branch-flip.md)

*[DAG]: Ориентированный ациклический граф
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[QCD]: Квантовая хромодинамика
