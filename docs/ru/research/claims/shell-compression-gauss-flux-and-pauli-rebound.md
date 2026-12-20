# Ряд сферического сжатия Гаусса–Грина, межсферная ёмкость ГЦК и стенка отскока Паули

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `nuclear-physics` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `168/188` · **Язык:** `ru-RU`
    - **Wikidata / Справочники:** [Логический синтез (`Q173198`)](https://www.wikidata.org/wiki/Q173198)

## Предпосылки

- [Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](../definitions/cuboctahedron-o2-3.md)
- [Лемма: l_1-тождество квадратной грани |C(A)| + |S(A)| = 128](04c-square-face-l1-identity.md)
- [Теорема A6: полупериод насыщения 256 и фазовое перемешивание](11b-a6-pauli-ceiling-mixing.md)
- [Теорема A8: порог дискретности 41 и мёртвая зона Гейзенберга](11c-a8-heisenberg-deadband-41.md)
- [Дискретная функция Грина и самосопряжённость графового оператора Дирака на ГЦК](fcc-dirac-green-function.md)

На координационных сферах $S_k$ ГЦК-решётки ($O_2(3) \times \mathbb{Z}/512\mathbb{Z}$) выполняются три точных закона сферического сжатия:


1.  **Телескопирование межсферных рёбер и знаменатели ряда Гаусса–Грина:** число рёбер между соседними сферами $S_{k-1}$ и $S_k$ равно $E(k-1 \leftrightarrow k) = |O_2(3)|\bigl(k^3 - (k-1)^3\bigr) = 12\bigl(k^3 - (k-1)^3\bigr)$ с кумулятивной суммой $\sum_{k=1}^K E(k-1 \leftrightarrow k) = 12 K^3$. Знаменатели первых семи оболочек $\Delta V_m = m^3 - (m-1)^3$ при $m = 1,\dots,7$ образуют последовательность $\{1,\, 7,\, 19,\, 37,\, 61,\, 91,\, 127 = Q_\square(3) - 1\}$, а рациональные частичные суммы $G_{\mathrm{FCC}}^{(M)}(k) = \sum_{m=k+1}^{k+M} \frac{3}{m^3 - (m-1)^3}$ ([функция Грина ГЦК](fcc-dirac-green-function.md "")) удовлетворяют универсальному центральному скачку:


$$
G_{\mathrm{FCC}}^{(M+1)}(0) - G_{\mathrm{FCC}}^{(M)}(1) \equiv d = 3 \qquad (\forall\,M \ge 1), \qquad G_{\mathrm{FCC}}^{(2)}(0) = 3 + \frac{3}{7} = \frac{24}{7}.
$$


2.  **Евклидово деление потолка Паули на порог Гейзенберга:** антиподальный затвор Паули $\Phi_{\mathrm{Pauli}}(3) = 256$ ([11b](11b-a6-pauli-ceiling-mixing.md "")) вмещает ровно $|\square(3)| = 6$ пороговых квантов $\Delta\varphi_{\mathrm{disc}}(3) = 41$ ([11c](11c-a8-heisenberg-deadband-41.md "")) с экваториальным остатком $10 = |O_2(3)| - 2$:


$$
256 = 6 \cdot 41 + 10.
$$


3.  **Три режима радиального сжатия оболочки и стенка отскока Паули:** при росте межсферного фазового градиента $|A_e|$ сжатие оболочки проходит:
   
   -  притягивающий режим ($|A_e| < 128$, в частности $|A_e| = 41$: $\mathcal{C}_3(41) = +87 > 0$, $\mathcal{S}_3(41) = +41 > 0$);
   -  седло перегиба ($|A_e| = Q_\square(3) = 128$: $\mathcal{C}_3(128) = 0$);
   -  отталкивающую стенку отскока Паули ($128 < |A_e| \le 256$), где $\mathcal{C}_3 < 0$, а на границе $|A_e| = 256$ притяжение сменяется максимальным отталкиванием $\mathcal{C}_3(256) = -128 < 0$, радиальный ток обращается в нуль $\mathcal{S}_3(256) = 0$ и знаменатель импеданса упирается в защитный пол $D_{\mathrm{shell}}(64, 256) = \varepsilon(3) = 8192 > 0$.

## Доказательство (`Machine`): [Формальная верификация ряда сферического сжатия Гаусса–Грина и стенки отскока Паули в Lean 4](../proofs/shell-compression-gauss-flux-and-pauli-rebound-lean4.md)

*Lean 4:* [`lean/MtCarrier/NuclearShells.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/NuclearShells.lean) · `gauss_green_compression_series_denominators_and_rational_bounds`

## Доказательство (`Text`): [Вывод телескопической формулы межсферных рёбер ГЦК, скачка G_FCC(0) - G_FCC(1) = 3 и стенки отскока Паули](../proofs/shell-compression-gauss-flux-and-pauli-rebound-text.md)

*Источник:* [`docs/ru/books/book1-monograph/ch09.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/books/book1-monograph/ch09.md)

1.  Суммирование $E(k-1 \leftrightarrow k) = 12(k^3 - (k-1)^3)$ по $k = 1,\dots,K$ телескопируется к $12(K^3 - 0^3) = 12 K^3$. Выделение первого члена $m = 1$ ($\Delta V_1 = 1^3 - 0^3 = 1$) из $G_{\mathrm{FCC}}^{(M+1)}(0) = \frac{3}{1} + \sum_{m=2}^{M+1}\frac{3}{m^3-(m-1)^3}$ даёт $3 + G_{\mathrm{FCC}}^{(M)}(1)$ при любом порядке усечения $M \ge 1$.
2.  Деление $256$ на $41$ с остатком даёт $256 = 6 \cdot 41 + 10$ ($0 \le 10 < 41$).
3.  Из определения кусочно-линейного ротатора на $\mathbb{Z}_{512}$ с $Q = 128$ получаем $(\mathcal{C}_3(41), \mathcal{S}_3(41)) = (87, 41)$, $(\mathcal{C}_3(128), \mathcal{S}_3(128)) = (0, 128)$ и $(\mathcal{C}_3(256), \mathcal{S}_3(256)) = (-128, 0)$, что останавливает дальнейшее радиальное сжатие сферы (`book1-monograph/ch09.md`, Теорема 9.2 и `NuclearShells.lean`).

## Следствия

- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[FCC]: Гранецентрированная кубическая решётка (Face-Centered Cubic)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[ГЦК]: Гранецентрированная кубическая решётка
