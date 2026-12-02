# Указатель формул

Полный указатель всех **21** нумерованных формул тома (`Индекс -> Контекст -> Формула`). Нажмите на номер любой формулы, чтобы перейти непосредственно к её выводу в тексте главы.

## [Ступень I. Устройство носителя и рождение трёхмерного пространства ($1 + 2^d = d^2$)](ch02.md)

**[(1)](ch02.md#eq:course-catalan)** · §2.1 — *Урок 1. Задача о самозамкнутом автомате: почему пространство трёхмерно и откуда берётся единица* · `eq:course-catalan`

$$
|\mathcal{B}(d)| \;=\; |\mathcal{A}(d)|
  \qquad\Longleftrightarrow\qquad
  1 + 2^d \;=\; d^2. \tag{1}
$$

---

**[(2)](ch02.md#eq:course-unit-catalan)** · §2.1 — *Урок 1. Задача о самозамкнутом автомате: почему пространство трёхмерно и откуда берётся единица* · `eq:course-unit-catalan`

$$
\mathbf{1 \;=\; d^2 - 2^d \;=\; 3^2 - 2^3 \;=\; 9 - 8 \;=\; \mu_{\mathrm{vac}}(3)}. \tag{2}
$$

---

**[(3)](ch02.md#eq:course-shells)** · §2.2 — *Урок 2. Почему строительный блок Вселенной — это 12-лучевой кубооктаэдр $O_2$* · `eq:course-shells`

$$
S_k(3) \;=\; 10\,k^2 + 2 \;\;=\;\; \bigl(N_{12} (3) - 2\bigr)k^2 + 2
    \qquad\Longrightarrow\qquad
    S_1 = \mathbf{12},\quad S_2 = \mathbf{42},\quad S_3 = \mathbf{92},\quad S_4 = \mathbf{162}, \tag{3}
$$

---

**[(4)](ch02.md#eq:course-ball-147)** · §2.2 — *Урок 2. Почему строительный блок Вселенной — это 12-лучевой кубооктаэдр $O_2$* · `eq:course-ball-147`

$$
B_3(3) \;=\; 1 + S_1 + S_2 + S_3 \;=\; 1 + 12 + 42 + 92 \;=\; \mathbf{147\text{ узлов}}. \tag{4}
$$

---

**[(5)](ch02.md#eq:course-iv-octal)** · §2.3 — *Урок 3. Три родные системы счисления кольца $\mathbb{Z}_{512}$: 9-битный провод, восьмеричный код $407_8$ и бабочка Грея* · `eq:course-iv-octal`

$$
\mathrm{IV}(3) \;=\; 263_{10} \;=\; 4\cdot 8^2 + 0\cdot 8^1 + 7\cdot 8^0 \;=\; \mathbf{407_8}, \tag{5}
$$

---

## [Ступень II. Математика и информатика внутри носителя](ch03.md)

**[(6)](ch03.md#eq:course-rotator-def)** · §3.1 — *Урок 4. Бабочка ротатора $(\mathcal{C},\mathcal{S})$, формула Эйлера $e^{i\pi}+1=0$ и постоянный вронскиан $\mathcal{W}\equiv 128$* · `eq:course-rotator-def`

$$
\mathcal{C}_3(\varphi) \;:=\; 128 - |\mathrm{wrap}_{512}(\varphi)|,
  \qquad
  \mathcal{S}_3(\varphi) \;:=\; \mathcal{C}_3(\varphi - 128), \tag{6}
$$

---

**[(7)](ch03.md#eq:course-rotator-square)** · §3.2 — *Урок 5. Как отдать ротатору и шагу Верле вообще всю арифметику (умножение без умножителей!)* · `eq:course-rotator-square`

$$
\mathrm{rotatorSquare}(u)
    \;:=\; \mathcal{F}_S\bigl(\mathcal{C}_3(0) - \mathcal{C}_3(u)\bigr) + \mathcal{F}_S\bigl(\mathcal{C}_3(0) - \mathcal{C}_3(u) + 1\bigr)
    \;=\; \frac{|u|(|u|-1)}{2} + \frac{(|u|+1)|u|}{2}
    \;\equiv\; u^2! \tag{7}
$$

---

**[(8)](ch03.md#eq:course-rotator-mul)** · §3.2 — *Урок 5. Как отдать ротатору и шагу Верле вообще всю арифметику (умножение без умножителей!)* · `eq:course-rotator-mul`

$$
\mathrm{rotatorSignedMul}(x,y)
    \;:=\; \bigl(\mathrm{rotatorSquare}(x + y) - \mathrm{rotatorSquare}(x - y)\bigr) \gg 2
    \;\equiv\; x \cdot y \qquad \forall\,(x,y)\in[-64,+64]^2! \tag{8}
$$

---

**[(9)](ch03.md#eq:course-five-ones)** · §3.3 — *Урок 6. Матанализ без континуума: точные интегралы Френеля, Якоби, Дирихле, Бесселя и пять лиц Единицы* · `eq:course-five-ones`

$$
\mathbf{1}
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
\operatorname{Log2}_{3,Q}(k,\mu) \;=\; 32\,Q^2\bigl(k Q + \mathcal{S}_Q(\mu)\bigr) + \mathcal{C}_Q(\mu)\mathcal{S}_Q(\mu)\Bigl(11\,Q + 3\bigl(\mathcal{C}_Q(\mu) - \mathcal{S}_Q(\mu)\bigr)\Bigr), \tag{10}
$$

---

## [Ступень III. Квантовая механика, электродинамика Максвелла и демоны Лапласа и Максвелла](ch04.md)

**[(11)](ch04.md#eq:course-heisenberg-41)** · §4.1 — *Урок 8. Мёртвая зона затвора $\Delta\varphi_{\mathrm{disc}} = 41$ и полное квантование всех наблюдаемых* · `eq:course-heisenberg-41`

$$
\Delta\varphi_{\mathrm{disc}}(3)
  \;=\; \frac{N_{\mathrm{ring}} (3) + N_\varphi(3) + |{\triangle}(3)|}{N_\varphi(3)}
  \;=\; \frac{512 + 13 + 8}{13}
  \;=\; \frac{533}{13}
  \;=\; \mathbf{41\text{ тик}}. \tag{11}
$$

---

**[(12)](ch04.md#eq:course-born)** · §4.2 — *Урок 9. Корпускулярно-волновой дуализм и вывод правила Борна $P(\mu) = \mu^2 / 512$ из пина переноса 9-битного сумматора* · `eq:course-born`

$$
N_{\mathrm{clicks}}(\mu) \;\equiv\; \mu^2
  \qquad\Longrightarrow\qquad
  P(\mu) \;=\; \frac{\mu^2}{512} \;=\; \frac{|\psi|^2}{N_{\mathrm{ring}} (3)}! \tag{12}
$$

---

**[(13)](ch04.md#eq:course-stokes-chern)** · §4.3 — *Урок 10. Матричные когомологии де Рама ($D_{k+1} D_k = 0$), формула Стокса и дискретные уравнения Максвелла* · `eq:course-stokes-chern`

$$
\mathbf{B} \;:=\; D_1\mathbf{A} \;=\; -512\,D_1\mathbf{k} \;=\; \mathbf{512\,\mathbf{n} \;\in\; 512\,\mathbb{Z}^F}! \tag{13}
$$

---

**[(14)](ch04.md#eq:course-ohm-rotator)** · §4.3 — *Урок 10. Матричные когомологии де Рама ($D_{k+1} D_k = 0$), формула Стокса и дискретные уравнения Максвелла* · `eq:course-ohm-rotator`

$$
V(\Delta\varphi) + I(\Delta\varphi) \;=\; \mathcal{C}_3(\Delta\varphi) + \mathcal{S}_3(\Delta\varphi) \;=\; (128 - \Delta\varphi) + \Delta\varphi \;\equiv\; \mathbf{128 \;=\; Q_\square(3)}! \tag{14}
$$

---

**[(15)](ch04.md#eq:course-power-4096)** · §4.3 — *Урок 10. Матричные когомологии де Рама ($D_{k+1} D_k = 0$), формула Стокса и дискретные уравнения Максвелла* · `eq:course-power-4096`

$$
P(\Delta\varphi) \;=\; V(\Delta\varphi)\cdot I(\Delta\varphi) \;=\; \mathcal{C}_3(\Delta\varphi)\,\mathcal{S}_3(\Delta\varphi) \;=\; (128 - \Delta\varphi)\,\Delta\varphi \;=\; 64^2 - (64 - \Delta\varphi)^2 \;\le\; \mathbf{4\,096 \;=\; K_P(3)^2}, \tag{15}
$$

---

**[(16)](ch04.md#eq:course-laplace-5184)** · §4.4 — *Урок 11. Почему невозможен Демон Лапласа ($64 \times 81 = 72^2$), но работает 12-лучевой Геометрический Демон Максвелла* · `eq:course-laplace-5184`

$$
K_P(3)\cdot |\mathcal{E}_{\mathrm{Heis}}|(3)
    \;=\; 64 \times 81
    \;=\; 8^2 \times 9^2
    \;=\; (8\times 9)^2
    \;=\; \mathbf{72^2 \;=\; \bigl(B_2(3)\bigr)^2 \;=\; 5\,184}! \tag{16}
$$

---

## [Ступень IV. Элементарные частицы, ядра, гравитация и космология](ch05.md)

**[(17)](ch05.md#eq:course-alpha-fs)** · §5.2 — *Урок 13. Симплициальный атлас $\mathcal{C}_{13}$, расшифровка «магических букв» групп симметрий, постоянная тонкой структуры $\alpha_{\mathrm{fs}}^{-1} = 137{,}035999\dots$ и спектр частиц* · `eq:course-alpha-fs`

$$
\alpha_{\mathrm{fs}}^{-1}(3)
    \;=\; \frac{A_{\mathrm{den}}(3) + B_{\mathrm{den}}(3)\sqrt{2}}{A_{\mathrm{num}}(3) + B_{\mathrm{num}}(3)\sqrt{2}}
    \;=\; \frac{17\,351\,739\,044 - 679\sqrt{2}}{131\,726 + 89\,441\,954\sqrt{2}}
    \;=\; \mathbf{137{,}035999187\dots} \tag{17}
$$

---

**[(18)](ch05.md#eq:course-carrier-second)** · §5.4 — *Урок 15. Секунда без атома цезия, полупериодное горлышко $\tau_{\mathrm{neck}} = 256$ и почему Вселенной не $13{,}8$, а $\sim 27{,}5\text{ млрд лет}$ (разгадка ранних галактик JWST)* · `eq:course-carrier-second`

$$
\mathcal{N}_{\mathrm{sec}}(3)
  \;=\; \Bigl\lfloor \frac{20}{17}\cdot 512^{16} \Bigr\rfloor
  \;\approx\; \mathbf{2{,}623617\times 10^{43}\text{ тактов/с}} \qquad (\text{согласие с } 1/h_T \text{ лучше } 0{,}017\%!). \tag{18}
$$

---

**[(19)](ch05.md#eq:course-true-two-epoch-age)** · §5.4 — *Урок 15. Секунда без атома цезия, полупериодное горлышко $\tau_{\mathrm{neck}} = 256$ и почему Вселенной не $13{,}8$, а $\sim 27{,}5\text{ млрд лет}$ (разгадка ранних галактик JWST)* · `eq:course-true-two-epoch-age`

$$
N_{\mathrm{total}}^{\mathrm{alg}}
    \;=\; \Bigl(\frac{c_0 }{c }\Bigr)^2 N_{\mathrm{wave}}^{\mathrm{alg}}
    \;=\; 2\,N_{\mathrm{wave}}^{\mathrm{alg}}
    \;\approx\; \mathbf{2{,}2796\times 10^{61}\text{ тактов}}
    \qquad \bigl(t_{\mathrm{total}} \;\longleftrightarrow\; \mathbf{26\text{--}27{,}54\text{ млрд лет}}!\bigr). \tag{19}
$$

---

## [Ступень V. Химия, таблица Менделеева и дизайн материалов](ch06.md)

**[(20)](ch06.md#eq:course-cooper-revival)** · §6.3 — *Урок 18. Куперовские пары $2e$, нитинол $\mathrm{TiNi}$ и высокотемпературные сверхпроводники* · `eq:course-cooper-revival`

$$
\mathcal{C}_3(2\times 256) \;=\; \mathcal{C}_3(512) \;=\; \mathcal{C}_3(0) \;=\; \mathbf{+128},
  \qquad
  \mathcal{S}_3(2\times 256) \;=\; \mathbf{0}! \tag{20}
$$

---

## [Ступень VII. Кремниевый чип и инженерные установки своими руками](ch08.md)

**[(21)](ch08.md#eq:course-vi-mppt)** · §8.2 — *Урок 23. Баллистическая энергетика, противофазная вихревая батарея, V-I инвертор ($k^* = 64$) и гравитационно-импедансный привод $833:1$* · `eq:course-vi-mppt`

$$
V(k) + I(k) \;\equiv\; 128 \;=\; Q_\square(3),
    \qquad
    P(k) \;=\; V(k)\,I(k) \;=\; (128 - k)\,k \;\le\; \mathbf{64^2 \;=\; 4\,096 \;=\; K_P(3)^2}, \tag{21}
$$

---
