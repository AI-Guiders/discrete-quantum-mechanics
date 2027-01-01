# Ступени масс протона и электрона и инфракрасная кулоновская лестница

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Proposition`) · **Домен:** `quantum-dynamics` · **Сорт:** `M->T` · **Статус:** `stable` · **Порядок в DAG:** `160/201` · **Язык:** `ru-RU`

## Предпосылки

- [Электрослабая полка Этажа 2 и лестница масс v, m_H, m_t](electroweak-scale-and-higgs-mass-ladder.md)
- [Кликовый атлас 13-узлового ядра C_13 и отсутствие 5-клик (K_{>=5} = 0)](17a-c13-clique-atlas-k4-k5.md)

На седьмой и восьмой ступенях лестницы масштабов с квантом упаковки $\delta_{\mathrm{pack}} = 1/24$ и $13$-узловым ядром $N_\varphi = 13$:

$$
m_p = \alpha_{\mathrm{fs}}\,m_H^{(\mathrm{bare})}\,(1 + \delta_{\mathrm{pack}}) = \frac{25}{48}\,\alpha_{\mathrm{fs}}\,v \approx 935{,}30\text{ МэВ}, \qquad
m_e = \frac{\alpha_{\mathrm{fs}}^2\,m_H}{N_\varphi} = \frac{\alpha_{\mathrm{fs}}^2\,m_H}{13} \approx 0{,}5133\text{ МэВ},
$$

а на инфракрасной кулоновской лестнице от комптоновского якоря электрона $\lambda_C$ каждый шаг растягивается на $\alpha_{\mathrm{fs}}^{-1}$:

$$
\lambda_{m+1} = \frac{\lambda_m}{\alpha_{\mathrm{fs}}}, \qquad
r_e = \alpha_{\mathrm{fs}}\,\lambda_C, \qquad
a_0 = \frac{\lambda_C}{\alpha_{\mathrm{fs}}}.
$$

## Доказательство (`Text`): [Вывод ступеней масс протона и электрона и кулоновской лестницы](../proofs/proton-and-electron-mass-ladder-text.md)

*Источник:* [`docs/ru/books/book1-monograph/ch05.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/books/book1-monograph/ch05.md)

1.  Барионный треугольник $K_3$ протона на следующей ступени после $m_H^{(\mathrm{bare})} = v/2$ приобретает фактор $\alpha_{\mathrm{fs}}(1 + \delta_{\mathrm{pack}}) = \frac{25}{24}\alpha_{\mathrm{fs}}$, откуда $m_p = \frac{25}{48}\alpha_{\mathrm{fs}} v$.
2.  Десятая ступень с ослаблением на $\alpha_{\mathrm{fs}}^2$ и делением на $N_\varphi = 13$ узлов одетого ядра даёт массу электрона $m_e = \frac{\alpha_{\mathrm{fs}}^2 m_H}{13}$, от комптоновской длины волны которого кулоновские степени $\alpha_{\mathrm{fs}}^{-1}$ последовательно порождают $r_e$, $\lambda_C$ и $a_0$.

## Следствия

- [Безразмерная иерархия гравитации alpha_G через alpha_fs^20](gravitational-coupling-hierarchy-alpha-g.md)
- [Сверхтонкое расщепление водорода 21 см из лестницы масс и магнитного момента клики K_3](hydrogen-21cm-hyperfine-splitting-from-mass-ladder.md)
- [Расщепление масс нуклонов: древесное m_n = m_p + 2 m_e и одетое (m_n - m_p)/m_e = 81/32](neutron-mass-splitting-81-32.md)
- [Двухфотонное время жизни пара-позитрония и масштабный мост аннигиляции M -> T (серия CE-A)](para-positronium-two-photon-lifetime-and-dipole-bridge.md)
- [Натяжение цветовой струны и масштаб конфайнмента Lambda_QCD](qcd-string-tension-and-lambda-qcd.md)
- [Лестница масс шести ароматов кварков (u, d, s, c, b, t)](quark-mass-ladder-six-flavors.md)
- [Релятивистский предел вырождения, масштаб Чандрасекара и остановка коллапса на потолке A7](relativistic-degeneracy-and-chandrasekhar-limit.md)
- [Сводная шкала длин от планковской ячейки до макромира](scale-ladder-planck-to-macro.md)
- [Механизм переброса фазовой ветви на O_2(3) при касании барионных клик K_3 и сверка с бенчмарком КХД-инстантонов ATLAS](../next-steps/qcd-instanton-branch-flip.md)

*[DAG]: Ориентированный ациклический граф
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
