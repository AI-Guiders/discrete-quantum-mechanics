---
type: Claim
title: "Голономия встречных волн Кэли–Вейерштрасса на Z_4q, поток вронскиана Коши–Римана и минимум энергии Парсеваля"
description: "На любом проективном кольце Z_4q (q > 0) квадратичная форма деструктивной интерференции прямой и отражённой волн Кэли обращается в нуль тогда и только тогда, когда дисбаланс норм равен нулю (delta = 0) и сдвиг фаз антиподален (dphi = 2q mod 4q), частотный вронскиан Коши–Римана совпадает с радиальным ростом интенсивности с бездивергентным 2D-током, а избыток энергии Парсеваля положителен вне экватора mu_+ = mu_-."
status: stable
tags: [claim, theorem, foundations, cayley-transform, counterwave-holonomy, wronskian, parseval, book5, dqm]
domain: foundations
sort: M
osn_kind: Theorem
wikidata: "Q847239"
depends_on:
  - definitions/polar-rotator-zq.md
  - claims/26a-constant-wronskian-and-newton-leibniz.md
  - claims/26b-weierstrass-circle-and-division-free-fields.md
language: ru-RU
generated:
  by: opencode-go/gemini-4-argon
  at: "2026-12-20T18:38:00Z"
---

Для любого четверть-периода $q > 0$ на кольце $\mathbb{Z}_{4q}$ с кусочно-линейным косинусом $\mathcal{C}_q(\Delta\varphi) \ge -q$ ([ротатор на $\mathbb{Z}_{4Q}$](../definitions/polar-rotator-zq.md)) и встречными амплитудами Кэли $\mu_\pm(\delta) = (c_0 \pm \delta)^2 + s_0^2 > 0$ ($c_0 > 0$) выполняются три безусловных конструктивных закона:

1. **Замок деструктивной интерференции на унитарном экваторе Кэли–Вейерштрасса:** дисбаланс квадратов норм прямой и отражённой волн равен $\mu_+(\delta) - \mu_-(\delta) \equiv 4 c_0 \delta$, а интенсивность встречной интерференции раскладывается в сумму двух неотрицательных слагаемых и обращается в нуль (как для одного канала, так и для суммы ортогональных каналов с весами $c_k > 0$) тогда и только тогда, когда $\delta = 0$ и фаза находится в антиподальной точке Паули $\Delta\varphi \equiv 2q \pmod{4q}$:

$$
I_q(\mu_+, \mu_-, \mathcal{C}_q(\Delta\varphi)) \equiv q(\mu_+ - \mu_-)^2 + 2\mu_+\mu_-\bigl(q + \mathcal{C}_q(\Delta\varphi)\bigr) = 0
\;\Longleftrightarrow\;
\bigl(\delta = 0 \;\land\; \operatorname{pauliPhaseDistNat}(q, \Delta\varphi) = 0\bigr).
$$

2. **Тождество Коши–Римана для частотного вронскиана и сохранение $2\mathrm{D}$-тока:** для гармонической пары $(U, V)$ с соотношениями Коши–Римана ($V_t = U_\delta$, $U_t = -V_\delta$) и Лапласа ($U_{\delta\delta} = -U_{tt}$, $V_{\delta\delta} = -V_{tt}$) частотный вронскиан тождественно равен радиальной полупроизводной интенсивности $W_t(U, V) := U V_t - V U_t \equiv U U_\delta + V V_\delta$, при $V = 0$ его радиальная производная сводится к вронскиану Йенсена–Пойа–Турана $U_t^2 - U U_{tt}$, а двумерный ток $(J_t, J_\delta) = (U V_t - V U_t,\, U V_\delta - V U_\delta)$ строго бездивергентен с неотрицательным источником Гаусса–Грина:

$$
\partial_t J_t + \partial_\delta J_\delta \equiv 0, \qquad \partial_\delta J_t - \partial_t J_\delta \equiv 2\bigl(U_\delta^2 + V_\delta^2\bigr) \ge 0.
$$

3. **Единственный минимум избытка энергии Парсеваля:** при любом положительном весе ядра $\Phi > 0$ масштабный избыток энергии Парсеваля тождественно равен полному квадрату $\Phi^2(\mu_+^2 + \mu_-^2 - 2\mu_+\mu_-) \equiv \Phi^2(\mu_+ - \mu_-)^2 \ge 0$ и обращается в нуль тогда и только тогда, когда $\mu_+ = \mu_-$.
