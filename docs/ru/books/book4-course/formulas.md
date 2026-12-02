# Указатель формул

Полный указатель всех **21** нумерованных формул тома (`Индекс -> Контекст -> Формула`). Нажмите на номер любой формулы, чтобы перейти непосредственно к её выводу в тексте главы.

## [Ступень I. Устройство носителя и рождение трёхмерного пространства](ch02.md)

**[(1)](ch02.md#eq:course-catalan)** · §2.1 — *Урок 1. Задача о самозамкнутом автомате: почему пространство трёхмерно и откуда берётся единица* · `eq:course-catalan`

$$
|\mathcal{B}(d)| \;=\; |\mathcal{A}(d)|
  \qquad\Longleftrightarrow\qquad
  1 + 2^d \;=\; d^2. \tag{1}
$$

*где:*

- $d$ — пространственная размерность решётки `[1, безразм.]`

- $M_d(\mathbb{Q})$ — полная матричная алгебра осевых переходов `[1, безразм.]`

---

**[(2)](ch02.md#eq:course-unit-catalan)** · §2.1 — *Урок 1. Задача о самозамкнутом автомате: почему пространство трёхмерно и откуда берётся единица* · `eq:course-unit-catalan`

$$
1 \;=\; d^2 - 2^d \;=\; 3^2 - 2^3 \;=\; 9 - 8 \;=\; \mu_{\mathrm{vac}}(3). \tag{2}
$$

---

**[(3)](ch02.md#eq:course-shells)** · §2.2 — *Урок 2. Почему строительный блок Вселенной — это двенадцатилучевой кубооктаэдр $O_2(3)$* · `eq:course-shells`

$$
S_k(3) \;=\; 10\,k^2 + 2
    \qquad\Longrightarrow\qquad
    S_1 = 12,\quad S_2 = 42,\quad S_3 = 92,\quad S_4 = 162, \tag{3}
$$

---

**[(4)](ch02.md#eq:course-ball-147)** · §2.2 — *Урок 2. Почему строительный блок Вселенной — это двенадцатилучевой кубооктаэдр $O_2(3)$* · `eq:course-ball-147`

$$
B_3(3) \;=\; 1 + S_1 + S_2 + S_3 \;=\; 1 + 12 + 42 + 92 \;=\; 147. \tag{4}
$$

---

**[(5)](ch02.md#eq:course-iv-octal)** · §2.3 — *Урок 3. Три родные системы счисления кольца $\mathbb{Z}_{512}$: девятибитный провод, восьмеричный код и бабочка Грея* · `eq:course-iv-octal`

$$
\mathrm{IV}(3) \;=\; 263_{10} \;=\; 4\cdot 8^2 + 0\cdot 8^1 + 7\cdot 8^0 \;=\; 407_8, \tag{5}
$$

---

## [Ступень II. Математика и информатика внутри носителя](ch03.md)

**[(6)](ch03.md#eq:course-rotator-def)** · §3.1 — *Урок 4. Бабочка ротатора на проекциях $\mathcal{C}_3$ и $\mathcal{S}_3$, формула Эйлера и постоянный вронскиан $\mathcal{W}_3$* · `eq:course-rotator-def`

$$
\mathcal{C}_3(\varphi) \;:=\; 128 - |\mathrm{wrap}_{512}(\varphi)|,
  \qquad
  \mathcal{S}_3(\varphi) \;:=\; \mathcal{C}_3(\varphi - 128). \tag{6}
$$

*где:*

- $\mathcal{C}_3$ — чётная проекция дискретной экспоненты Эйлера `[1, шаг фазы]`

- $\mathcal{S}_3$ — нечётная проекция дискретной экспоненты Эйлера `[1, шаг фазы]`

- $Q_\square$ — четверть-период фазового кольца (128) `[1, шаг фазы]`

---

**[(7)](ch03.md#eq:course-rotator-square)** · §3.2 — *Урок 5. Как отдать ротатору и шагу Верле всю арифметику (умножение без умножителей)* · `eq:course-rotator-square`

$$
\mathrm{rotatorSquare}(u)
    \;:=\; \mathcal{F}_S\bigl(\mathcal{C}_3(0) - \mathcal{C}_3(u)\bigr) + \mathcal{F}_S\bigl(\mathcal{C}_3(0) - \mathcal{C}_3(u) + 1\bigr)
    \;=\; \frac{|u|(|u|-1)}{2} + \frac{(|u|+1)|u|}{2}
    \;\equiv\; u^2. \tag{7}
$$

---

**[(8)](ch03.md#eq:course-rotator-mul)** · §3.2 — *Урок 5. Как отдать ротатору и шагу Верле всю арифметику (умножение без умножителей)* · `eq:course-rotator-mul`

$$
\mathrm{rotatorSignedMul}(x,y)
    \;:=\; \frac{\mathrm{rotatorSquare}(x + y) - \mathrm{rotatorSquare}(x - y)}{4}
    \;\equiv\; x \cdot y \qquad \forall\,(x,y)\in[-64,+64]^2. \tag{8}
$$

---

**[(9)](ch03.md#eq:course-five-ones)** · §3.3 — *Урок 6. Матанализ без континуума: точные интегралы Френеля, Якоби, Дирихле, Бесселя и пять лиц Единицы* · `eq:course-five-ones`

$$
1
    \;=\; d^2 - 2^d
    \;=\; \frac{\mathcal{W}_3(\varphi)}{128}
    \;=\; \frac{P_x(\varphi)^2 + P_y(\varphi)^2}{P_r(\varphi)^2}
    \;=\; \chi(\mathcal{C}_{13})
    \;=\; 25\cdot 41 - 2\cdot 512
    \;=\; 197\cdot 13 - 5\cdot 512
    \;=\; 417\cdot 97 - 79\cdot 512
    \;=\; 183\cdot 263 - 94\cdot 512. \tag{9}
$$

---

**[(10)](ch03.md#eq:course-rotator-log-pow)** · §3.3 — *Урок 6. Матанализ без континуума: точные интегралы Френеля, Якоби, Дирихле, Бесселя и пять лиц Единицы* · `eq:course-rotator-log-pow`

$$
\operatorname{Log2}_{3,Q}(k,\mu) \;=\; 32\,Q^2\bigl(k Q + \mathcal{S}_Q(\mu)\bigr) + \mathcal{C}_Q(\mu)\mathcal{S}_Q(\mu)\Bigl(11\,Q + 3\bigl(\mathcal{C}_Q(\mu) - \mathcal{S}_Q(\mu)\bigr)\Bigr). \tag{10}
$$

---

## [Ступень III. Квантовая механика, электродинамика Максвелла и демоны Лапласа и Максвелла](ch04.md)

**[(11)](ch04.md#eq:course-heisenberg-41)** · §4.1 — *Урок 8. Мёртвая зона затвора $\Delta\varphi_{\mathrm{disc}}$ и полное квантование всех наблюдаемых* · `eq:course-heisenberg-41`

$$
\Delta\varphi_{\mathrm{disc}}(3)
  \;=\; \frac{ N_{\mathrm{ring}} (3) + \Delta\varphi_{\mathrm{seam}}(3)}{N_\varphi(3)}
  \;=\; \frac{512 + 21}{13}
  \;=\; \frac{533}{13}
  \;=\; 41. \tag{11}
$$

*где:*

- $\Delta\varphi_{\mathrm{disc}}$ — целочисленный порог квантования (мёртвая зона затвора 41) `[1, шаг фазы]`

- $N_{\mathrm{ring}}$ — полный период фазового кольца (512) `[1, шаг фазы]`

- $\Delta\varphi_{\mathrm{seam}}$ — угловой шов одной грани кубооктаэдра (21) `[1, шаг фазы]`

- $N_\phi$ — число узлов причинного ядра кубооктаэдра (13) `[1, узлов]`

---

**[(12)](ch04.md#eq:course-born)** · §4.2 — *Урок 9. Корпускулярно-волновой дуализм и вывод правила Борна из пина переноса девятибитного сумматора* · `eq:course-born`

$$
\varphi_{\mathrm{bg}} \in \bigl\{512 - \mu^2,\; \dots,\; 511\bigr\}
  \qquad\Longrightarrow\qquad
  N_{\mathrm{clicks}}(\mu) \;\equiv\; \mu^2,
  \qquad
  P(\mu) \;=\; \frac{\mu^2}{512} \;=\; \frac{|\psi|^2}{ N_{\mathrm{ring}} (3)}. \tag{12}
$$

---

**[(13)](ch04.md#eq:course-stokes-chern)** · §4.3 — *Урок 10. Матричные когомологии де Рама, формула Стокса и дискретные уравнения Максвелла* · `eq:course-stokes-chern`

$$
\mathbf{B} \;:=\; D_1\mathbf{A} \;=\; -512\,D_1\mathbf{k} \;=\; 512\,\mathbf{n} \;\in\; 512\,\mathbb{Z}^F. \tag{13}
$$

---

**[(14)](ch04.md#eq:course-ohm-rotator)** · §4.3 — *Урок 10. Матричные когомологии де Рама, формула Стокса и дискретные уравнения Максвелла* · `eq:course-ohm-rotator`

$$
V(\Delta\varphi) + I(\Delta\varphi) \;=\; \mathcal{C}_3(\Delta\varphi) + \mathcal{S}_3(\Delta\varphi) \;=\; (128 - \Delta\varphi) + \Delta\varphi \;\equiv\; 128 \;=\; Q_\square(3). \tag{14}
$$

---

**[(15)](ch04.md#eq:course-power-4096)** · §4.3 — *Урок 10. Матричные когомологии де Рама, формула Стокса и дискретные уравнения Максвелла* · `eq:course-power-4096`

$$
P(\Delta\varphi) \;=\; V(\Delta\varphi)\cdot I(\Delta\varphi) \;=\; \mathcal{C}_3(\Delta\varphi)\,\mathcal{S}_3(\Delta\varphi) \;=\; (128 - \Delta\varphi)\,\Delta\varphi \;=\; 64^2 - (64 - \Delta\varphi)^2 \;\le\; 4\,096 \;=\; K_P(3)^2, \tag{15}
$$

---

**[(16)](ch04.md#eq:course-laplace-5184)** · §4.4 — *Урок 11. Почему невозможен Демон Лапласа, но работает двенадцатилучевой Геометрический Демон Максвелла* · `eq:course-laplace-5184`

$$
K_P(3)\cdot |\mathcal{E}_{\mathrm{Heis}}|(3)
    \;=\; 64 \times 81
    \;=\; 8^2 \times 9^2
    \;=\; (8\times 9)^2
    \;=\; 72^2 \;=\; \bigl(B_2(3)\bigr)^2 \;=\; 5\,184. \tag{16}
$$

---

## [Ступень IV. Элементарные частицы, ядра, гравитация и космология](ch05.md)

**[(17)](ch05.md#eq:course-alpha-fs)** · §5.2 — *Урок 13. Симплициальный атлас $\mathcal{C}_{13}$, расшифровка «магических букв» групп симметрий, постоянная тонкой структуры $\alpha_{\mathrm{fs}}$ и спектр частиц* · `eq:course-alpha-fs`

$$
\alpha_{\mathrm{fs}}^{-1}(3)
    \;=\; \frac{A_{\mathrm{den}}(3) + B_{\mathrm{den}}(3)\sqrt{2}}{A_{\mathrm{num}}(3) + B_{\mathrm{num}}(3)\sqrt{2}}
    \;=\; \frac{17\,351\,739\,044 - 679\sqrt{2}}{131\,726 + 89\,441\,954\sqrt{2}}
    \;=\; 137{,}035\,999\,187\dots, \tag{17}
$$

---

**[(18)](ch05.md#eq:course-carrier-second)** · §5.4 — *Урок 15. Секунда без атома цезия, полупериодное горлышко и двухэпоховая космология* · `eq:course-carrier-second`

$$
\mathcal{N}_{\mathrm{sec}}(3)
  \;=\; \Bigl\lfloor \frac{20}{17}\cdot 512^{16} \Bigr\rfloor
  \;\approx\; 2{,}623617\times 10^{43}\text{ тактов/с}. \tag{18}
$$

---

**[(19)](ch05.md#eq:course-true-two-epoch-age)** · §5.4 — *Урок 15. Секунда без атома цезия, полупериодное горлышко и двухэпоховая космология* · `eq:course-true-two-epoch-age`

$$
N_{\mathrm{wave}}^{\mathrm{alg}}
    \;=\; \frac{11}{40}\left(\frac{E_0}{\Theta_{\mathrm{CMB}}}\right)^{\!2}\sqrt{\frac{\alpha_{\mathrm{fs}}}{8}}
    \;\approx\; 1{,}1398\times 10^{61}, \qquad
    N_{\mathrm{total}}^{\mathrm{alg}}
    \;=\; \left(\frac{c_0}{c}\right)^2 N_{\mathrm{wave}}^{\mathrm{alg}}
    \;=\; 2\,N_{\mathrm{wave}}^{\mathrm{alg}}. \tag{19}
$$

---

## [Ступень V. Химия, таблица Менделеева и дизайн материалов](ch06.md)

**[(20)](ch06.md#eq:course-cooper-revival)** · §6.3 — *Урок 18. Куперовские пары, нитинол и высокотемпературные сверхпроводники* · `eq:course-cooper-revival`

$$
\mathcal{C}_3(2\times 256) \;=\; \mathcal{C}_3(512) \;=\; \mathcal{C}_3(0) \;=\; +128,
  \qquad
  \mathcal{S}_3(2\times 256) \;=\; 0. \tag{20}
$$

---

## [Ступень VII. Кремниевый чип и инженерные установки своими руками](ch08.md)

**[(21)](ch08.md#eq:course-vi-mppt)** · §8.2 — *Урок 23. Баллистическая энергетика, противофазная вихревая батарея, фазовый инвертор и гравитационно-импедансный привод* · `eq:course-vi-mppt`

$$
V(k) + I(k) \;\equiv\; 128 \;=\; Q_\square(3),
    \qquad
    P(k) \;=\; V(k)\,I(k) \;=\; (128 - k)\,k \;\le\; 64^2 \;=\; 4\,096 \;=\; K_P(3)^2, \tag{21}
$$

---
