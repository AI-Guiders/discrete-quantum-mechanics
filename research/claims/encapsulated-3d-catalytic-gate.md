---
type: Claim
title: "Открытие каталитических ворот в инкапсулированном 3D-автомате"
description: "На выходе инкапсулированного 3D-автомата инертный растворитель (фаза 41) оставляет затвор закрытым (|Phi_raw| = 25 < 41), а полость катализатора O_2(3) (фаза 139) перебрасывает фазу за седло (|Phi_gate| = 160 > 128)."
status: stable
tags: [claim, theorem, chemistry, catalysis, 3d-automaton, cuboctahedron, dqm]
domain: chemistry
sort: M
osn_kind: Theorem
depends_on:
  - claims/22e-coherent-barrier-collapse-139.md
  - claims/multibody-holonomy-bilinear-operators.md
  - operators/heisenberg-pauli-gate-and-energy-operator.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T21:30:00Z"
---

Для центральной молекулы с амплитудой $\mu_{\mathrm{center}} = N_\varphi = 13$ на входе инкапсулированного 3D-автомата $\Psi_{\mathrm{out}} = \mathrm{runCarrierAutomatonOp}(3, t, \Psi_{\mathrm{in}})$:

1. в инертной тепловой оболочке растворителя ($\varphi_{\mathrm{env}} = \Delta\varphi_{\mathrm{disc}} = 41$, $C(41) = +87$) продольный вклад $12$ лучей $O_2(3)$ повышает импеданс до $D_{\mathrm{uncat}}(13) = 206\,260$, откуда

$$
|\Phi_{\mathrm{raw}}| = \left\lfloor \frac{64 \cdot 12 \cdot 169 \cdot 41}{206\,260} \right\rfloor = 25 < \Delta\varphi_{\mathrm{disc}} = 41 \implies \Phi_{\mathrm{gate}} = 0;
$$

2. в координационной полости катализатора $O_2(3)$ ($\varphi_{\mathrm{env}} = A_{\mathrm{coh}} = 139$, $C(139) = -11$, $S(139) = +117$) $12$ отрицательных вкладов компенсируют барьер узла, снижая импеданс до $D_{\mathrm{cat}}(13) = 7\,516$ и открывая затвор за $t = 1$ такт:

$$
|\Phi_{\mathrm{gate}}| = 160 > Q_\square = 128 \implies C(\Phi_{\mathrm{gate}}) = -32 < 0.
$$
