# 20. Лемма: нулевой след безмассовой упругой волны Tr(h^wave) = 0

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Lemma`) · **Домен:** `gravity` · **Сорт:** `M->T` · **Статус:** `stable` · **Язык:** `ru-RU`

## Предпосылки (сгенерировано из `depends_on`)

- [09b. Теорема A3: дискретная унитарность (сохранение квадратичной нормы)](09b-a3-unitarity.md)
- [11a. Теорема A7: потолок плотности четверть-диска rho_q <= 4096](11a-a7-density-ceiling.md)
- [20a. Гравитация как упругая деформация океана и дискретный тензор Эйнштейна](20a-gravity-elastic-regge-einstein.md)
- [Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](../definitions/cuboctahedron-o2-3.md)

## Утверждение

Если упругая волна деформации на решётке $O_2(3)$ ([20a](20a-gravity-elastic-regge-einstein.md)) является безмассовой ($\omega = ck$) и распространяется при условиях локального сохранения нормы ($A_3$, [09b](09b-a3-unitarity.md)) и конечного потолка объёмной жёсткости $K_P = 64$ ($A_7$, [11a](11a-a7-density-ceiling.md)), то след её пространственного тензора деформации равен нулю:

$$
\operatorname{Tr}\bigl(h^{\mathrm{wave}}\bigr) = 6\,\frac{\delta\rho}{\rho_{\mathrm{vac}}} = 0.
$$

## Доказательство (`Text`): [Доказательство запрета объёмного сжатия и условия Tr(h^wave) = 0](../proofs/20-incompressible-traceless-wave-lemma-text.md)

*Источник:* [`book/sources/chapters/06-si-sm.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/06-si-sm.tex)

1. **Вычисление следа $\operatorname{Tr}(h)$ на звезде $O_2(3)$:** по определению усреднённого по $12$-лучевой звезде тензора деформации $h_{ij} = \frac{2d}{|O_2(3)|}\sum_{e \in O_2(3)} \varepsilon_e\,\hat e_i \hat e_j$ при $d = 3$, $|O_2(3)| = 12$ и единичной длине направляющих векторов ($\sum_{i=1}^3 \hat e_i^2 = 1$) взятие следа даёт:

    $$
    \operatorname{Tr}(h) = \sum_{i=1}^3 h_{ii} = \frac{6}{12}\sum_{e \in O_2(3)} \varepsilon_e \left(\sum_{i=1}^3 \hat e_i^2\right) = \frac{1}{2}\sum_{e \in O_2(3)} \varepsilon_e = 6\,\bar{\varepsilon},
    $$

    где $\bar{\varepsilon} := \frac{1}{12}\sum_{e \in O_2(3)} \varepsilon_e = \delta\rho / \rho_{\mathrm{vac}}$ — среднее по звезде относительное изменение плотности океана.
2. **Запрет свободного объёмного сжатия на безмассовом фронте:**
    - В сорте $\mathcal{M}$ дискретная унитарность $A_3$ ([09b](../claims/09b-a3-unitarity.md)) сохраняет локальную квадратичную норму $\mu_0^2 + \mu_1^2$ в каждой ячейке при сдвиге фазы; океан локально несжимаем.
    - Одновременно предельная мантисса $K_P = 64$ ($A_7$, [11a](../claims/11a-a7-density-ceiling.md)) задаёт конечную жёсткость среды: любое ненулевое объёмное сжатие $\bar{\varepsilon} \ne 0$ порождает локальную плотность энергии упругого сжатия $\propto K_P^2\,\bar{\varepsilon}^2$ и восстанавливающую продольную силу давления (т.е. либо продольную моду, либо массивную щель, не лежащую на безмассовом световом конусе $\omega = c k$).
    - Для свободного безмассового волнового фронта в пустом океане плотность обязана оставаться на равновесном фоне ($\bar{\varepsilon} = \delta\rho/\rho_{\mathrm{vac}} = 0$), откуда немедленно следует $\operatorname{Tr}(h^{\mathrm{wave}}) = 6\bar{\varepsilon} = 0$.

## Следствия (где используется)

- [20c. Две поперечные поляризации гравитационных волн (+, x)](20c-gravitational-waves-two-polarizations.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [20a. Гравитация как упругая деформация океана и дискретный тензор Эйнштейна](20a-gravity-elastic-regge-einstein.md) | [20b. Равенство gamma_PPN = 1 и отклонение света из тензорного тождества O_2(3)](20b-gravity-ppn-gamma-1-light-deflection.md) →
