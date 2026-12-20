---
type: Proof
title: "Текстовое доказательство U(1)-инвариантности и C/P/T-симметрии A14"
description: "Инвариантность кограницы d_0 при глобальном сдвиге фаз U(1), зарядовое сопряжение C через C(-a)=C(a), S(-a)=-S(a), пространственная инверсия P и обращение времени T."
status: stable
tags: [proof, text-proof, a14, u1, cpt, symmetry, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Proof
kind: Text
proves: "claims/11d-a14-u1-cpt-symmetry.md"
file: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T13:50:00Z"
---

Глобальный калибровочный сдвиг всех фаз на константу $c \in \mathbb{Z}_{512}$ ($\varphi(x) \mapsto \varphi(x) + c \pmod{512}$) оставляет инвариантными все рёберные разности фаз:

$$
(d_0(\varphi + c))_e = (\varphi(y) + c) - (\varphi(x) + c) = (d_0\varphi)_e,
$$

что обеспечивает точную глобальную $\mathrm{U}(1)$-симметрию динамики.

Дискретные симметрии $C$, $P$ и $T$ реализуются на структуре $O_2(3) \times \mathbb{Z}_{512}$ раздельно:

1. зарядовое сопряжение $C$ ($a \mapsto -a$ на $\mathbb{Z}_{512}$) сохраняет косинусную проекцию грани и меняет знак синусной:

    $$
    C(-a) = 128 - |-a| = C(a), \qquad S(-a) = -S(a) \quad (a \ne 0, 256);
    $$

2. пространственная инверсия $P$ ($x \mapsto -x$) сохраняет координационную оболочку по [08b](../claims/08b-a2-locality.md) ($-O_2(3) = O_2(3)$);
3. обращение времени $T$ задаётся точной инволюцией симплектического шага Верле ([10](../claims/10-symplectic-verlet-a13.md)): замена $(q', p') \leftrightarrow (q, p)$ переводит прямой шаг $q' \equiv 2q - p + \Phi$ в обратный $p \equiv 2p' - q' + \Phi \pmod{512}$.
