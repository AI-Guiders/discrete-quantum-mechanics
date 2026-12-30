# Ковалентные радиусы первых трёх периодов и кратных связей

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `chemistry` · **Сорт:** `M->T` · **Статус:** `stable` · **Порядок в DAG:** `101/199` · **Язык:** `ru-RU`

## Предпосылки

- [Лемма: вписанная сфера, отношение kappa = 1/sqrt(2) и фактор поверхности O_2(3)](07b-cuboctahedron-spheres-and-surface.md)
- [Кликовый атлас 13-узлового ядра C_13 и отсутствие 5-клик (K_{>=5} = 0)](17a-c13-clique-atlas-k4-k5.md)

При боровском радиусе $a_0$, $\kappa = 1/\sqrt{2}$ и $\kappa_{\mathrm{hex}} = \sqrt{3}/2$ ковалентные радиусы водорода, элементов $2$-го и $3$-го периодов для кратности $b \in \{1, \tfrac{3}{2}, 2, 3\}$ равны:

$$
r_{\mathrm{cov}}(\mathrm{H}) = \kappa\,a_0, \qquad R_e(\mathrm{H}_2) = \frac{a_0}{\kappa} = \sqrt{2}\,a_0,
$$

$$
r_{\mathrm{cov}}^{(1)}(Z) = \frac{39 - 2Z}{13}\,\kappa\,a_0 \quad (Z \in \{4,\dots,9\}), \qquad r_{\mathrm{cov}}^{(n=3)}(Z_3) = r_{\mathrm{cov}}^{(1)}(Z_3 - 8) + \frac{12}{13}\,\kappa\,a_0 \quad (Z_3 \in \{14,15,16\}),
$$

$$
r_{\mathrm{cov}}^{(b)}(Z) = \kappa_{\mathrm{hex}}^{\,b-1}\,r_{\mathrm{cov}}^{(1)}(Z).
$$

## Доказательство (`Text`): [Вывод ковалентных радиусов первых трёх периодов и кратных связей](../proofs/covalent-radii-periods-1-to-3-text.md)

*Источник:* [`docs/ru/making-of/vol5-chemistry/ch03.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol5-chemistry/ch03.md)

1.  Базовый шаг $1s$-оболочки на ГЦК-решётке равен проекции вписанной сферы $r_{\mathrm{cov}}(\mathrm{H}) = \kappa\,a_0$ ($\kappa = 1/\sqrt{2}$), откуда равновесная длина связи $\mathrm{H}_2$ равна $R_e(\mathrm{H}_2) = 2\kappa\,a_0 = a_0/\kappa = \sqrt{2}\,a_0$.
2.  Во $2$-м периоде ($Z \in \{4,\dots,9\}$) линейное сжатие $d$-мерной оболочки $13$-узловым ядром $N_\varphi = 13$ даёт $r_{\mathrm{cov}}^{(1)}(Z) = \bigl(d - \frac{2Z}{N_\varphi}\bigr)\kappa\,a_0 = \frac{39 - 2Z}{13}\kappa\,a_0$; добавление оболочки $3$-го периода ($Z_3 \in \{14,15,16\}$) сдвигает радиус на $12$-вершинный шаг $\frac{12}{13}\kappa\,a_0$.
3.  Кратная связь ($b > 1$) реализуется в гексагональном срезе $\{111\}$ кубооктаэдра с геометрическим фактором $\kappa_{\mathrm{hex}} = \sqrt{3}/2$, откуда $r_{\mathrm{cov}}^{(b)}(Z) = \kappa_{\mathrm{hex}}^{b-1}\,r_{\mathrm{cov}}^{(1)}(Z)$.

## Доказательство (`Empirical`): [Эмпирическая сверка ковалентных радиусов и углов гидридов с NIST / CRC](../proofs/nist-radii-angles-water-empirical.md)

*План эксперимента:* [План NIST-QC-01: сверка безпараметрических формул квантовой химии со справочником NIST / CRC](../plans/nist-quantum-chemistry-benchmark-plan.md)

*Погрешность / мера согласия:* r_cov <= 1.7%; angles <= 0.32 deg (H2O: +0.03 deg)

| Величина | Расчёт модели | Эксперимент (NIST / CRC) | Ошибка |
| :--- | :---: | :---: | :---: |
| $r_{\mathrm{cov}}(\mathrm{Be\dots F})$ ($Z=4\dots 9$) | $0.892,\ 0.835,\ 0.777,\ 0.720,\ 0.662,\ 0.604\text{ \AA}$ | $0.90,\ 0.84,\ 0.77,\ 0.715,\ 0.66,\ 0.60\text{ \AA}$ | $< 0.93\%$ |
| $r_{\mathrm{cov}}(\mathrm{Si, P, S})$ ($Z=14\dots 16$) | $1.123,\ 1.065,\ 1.007\text{ \AA}$ | $1.110,\ 1.070,\ 1.025\text{ \AA}$ | $0.47\text{--}1.7\%$ |
| Кратные связи $\mathrm{C=C},\ \mathrm{C=O},\ \mathrm{N\equiv N}$ | $1.346,\ 1.246,\ 1.079\text{ \AA}$ | $1.339,\ 1.235,\ 1.098\text{ \AA}$ | $0.53\text{--}1.67\%$ |
| Углы $\mathrm{CH}_4,\ \mathrm{NH}_3,\ \mathrm{H}_2\mathrm{O}$ | $109.47^\circ,\ 106.96^\circ,\ 104.48^\circ$ | $109.47^\circ,\ 107.28^\circ,\ 104.45^\circ$ | $0.00^\circ,\ -0.32^\circ,\ +0.03^\circ$ |

## Следствия

- [Энергия диссоциации молекулы водорода H_2](hydrogen-molecule-dissociation-h2.md)
- [Диофантов отбор полимерных хребтов Z_1 + Z_2 = 13](peptide-backbone-diophantine-13.md)
- [Сводная шкала длин от планковской ячейки до макромира](scale-ladder-planck-to-macro.md)
- [Подавление бокового pi-перекрывания в третьем периоде](silicon-pi-bond-suppression.md)
- [Геометрия двойной спирали B-ДНК и обратимость штрихкода большой бороздки](../next-steps/b-dna-helix-geometry-and-major-groove-barcode.md)
- [Ко-трансляционная укладка белка за линейное время O(L) и геометрия вторичных структур Полинга–Кори](../next-steps/cotranslational-linear-protein-folding-and-pauling-corey.md)
- [Метод функционала плотности (DFT Кон–Шэма)](../theories/kohn-sham-dft.md)

*[DAG]: Ориентированный ациклический граф
*[DFT]: Метод функционала плотности (Density Functional Theory)
*[NIST]: Национальный институт стандартов и технологий США
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[ГЦК]: Гранецентрированная кубическая решётка
