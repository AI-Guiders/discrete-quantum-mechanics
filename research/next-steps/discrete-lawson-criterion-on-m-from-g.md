---
type: Note
title: "Дискретный аналог критерия Лоусона из одного такта g (счёт 81/512 в M и переход к T)"
description: "Из кода одного тика g (c-physics/src/dqm.c) без вероятностей на M выводятся точные целочисленные пороги затвора Паули (mu >= 46, |wrap(phi1-phi0)| < 41 -> ровно 81 состояние из 512, выброс 256 тиков = 6 квантов n_E) и баланс удержания f_dense * tau_E >= (256/243) * n_E (при n_E = 6: tau_E >= 7 тактов). Интерпретация отношения 81/512 как вероятности возникает только на уровне T."
status: draft
tags: [next-steps, lawson, fusion, pauli-gate, carrier, dqm]
domain: quantum-dynamics
sort: M->T
osn_kind: Note
depends_on:
  - claims/11b-a6-pauli-ceiling-mixing.md
  - claims/11c-a8-heisenberg-deadband-41.md
  - definitions/pauli-density-threshold.md
  - operators/heisenberg-pauli-gate-and-energy-operator.md
language: ru-RU
generated:
  by: opencode/gemini-helium
  at: "2026-12-30T15:00:00Z"
---

# Дискретный аналог критерия Лоусона из одного такта $g$

## 1. Точные целочисленные пороги в $g$ (сорт $\mathcal{M}$, без вероятностей)

Из реализации одного тика носителя `c-physics/src/dqm.c` (`dqm_holonomy_gate`, `dqm_pauli_impulse`, `dqm_verlet_step`):

1. **Порог плотности затвора Паули:**
   $$
   \mu_0^2 > \frac{K_P^2}{2} = 2048 \quad\land\quad \mu_1^2 > 2048 \quad\Longleftrightarrow\quad \mu_0 \ge 46,\;\; \mu_1 \ge 46
   $$
   ($45^2 = 2025 < 2048 < 2116 = 46^2$).
2. **Точное число резонансных разностей фаз на кольце $\mathbb{Z}_{512}$:**
   $$
   \bigl|\operatorname{wrap}(\varphi_1 - \varphi_0)\bigr| < \Delta\varphi_{\mathrm{disc}} = 41
   $$
   выделяет ровно **$81$ состояние** ($-40, \dots, +40$) из **$512$** элементов кольца $\mathbb{Z}_{512}$.
   На уровне $\mathcal{M}$ никакой вероятности нет: $81$ и $512$ — детерминированный счёт состояний.
3. **Энергетический порог ворот голономии:**
   $$
   64\,|z_{\mathrm{drive}}| \;\ge\; 41\,\bigl(z_r + 128\,\mu_c^2 + 8192\bigr).
   $$
4. **Выброс одного срабатывания Паули:**
   $256$ фазовых тиков на $\mathbb{Z}_{512}$, что на лестнице $n_E = \lfloor |\Phi| / 41 \rfloor$ составляет ровно:
   $$
   n_E^{\mathrm{Pauli}} = \left\lfloor \frac{256}{41} \right\rfloor = 6 \quad (\text{остаток } 10).
   $$
5. **Точный суммарный бюджет по полному обороту кольца $\mathbb{Z}_{512}$:**
   $$
   81 \cdot 6 = 486 \text{ квантов } n_E \text{ на } 512 \text{ состояний} \quad \Longleftrightarrow \quad \frac{486}{512} = \frac{243}{256}.
   $$

## 2. Баланс удержания (переход к сорту $\mathcal{T}$)

**Интерпретация отношения $81 / 512$ как частоты/вероятности $p_{\mathrm{phase}}$** возникает только на макроуровне $\mathcal{T}$ (после фазового перемешивания и огрубления $\mathcal{B}_N$). Для конечной области $\Omega$ с долей плотных ячеек $f_{\mathrm{dense}} = N_{\mathrm{dense}} / V$, средней энергией $\bar{n}_E$ и временем удержания $\tau_E$ (в тактах) баланс энергии $R_{\mathrm{fus}} E_{\mathrm{step}} \tau_E \ge U$ даёт:

$$
243 \cdot f_{\mathrm{dense}} \cdot \tau_E \;\ge\; 256 \cdot \bar{n}_E \qquad (\mu_0, \mu_1 \ge 46).
$$

В частности, при полном возбуждении ($\bar{n}_E = 6$, $f_{\mathrm{dense}} = 1$):

$$
\tau_E^{\min} = \left\lceil \frac{6 \cdot 256}{243} \right\rceil = \left\lceil \frac{1536}{243} \right\rceil = 7 \text{ тактов}.
$$

Два естественных предела прямо из структуры $g$:
- **снизу:** при $\mu < 46$ или $|\Phi_{\mathrm{raw}}| < 41$ реакция не запускается;
- **сверху:** амплитуда и плотность ограничены потолками $|\Phi| \le 256$ и $\mu \le K_P = 64$.

## 3. Честная граница и что ещё нужно вывести

Это точный критерий самоподдерживающегося возбуждения **самого носителя $g$** (уровень ячейки), а не численный порог реальной D–T реакции ($n T \tau_E \sim 3 \times 10^{21}\;\text{м}^{-3}\cdot\text{кэВ}\cdot\text{с}$). Для реального термоядерного синтеза требуется вывести:
1. дискретное сечение перестройки самих барионных клик $K_3$ ($\sigma_{\mathrm{tick}}$) вместо одиночного затвора Паули;
2. потери на тормозное излучение сквозь границу $\partial \Omega$;
3. численный замер фактической доли срабатываний `pauli_cells` на живой эволюции плотной коробки в `c-physics` (без предположения равномерности на $\mathbb{Z}_{512}$).
