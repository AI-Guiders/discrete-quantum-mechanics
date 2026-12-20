---
type: Claim
title: "Сверхтонкое расщепление водорода 21 см из лестницы масс и магнитного момента клики K_3"
description: "Контактное магнитное взаимодействие Ферми в состоянии 1S_{1/2} при подстановке выведенных в ДКМ отношения масс m_e/m_p = (24/325) alpha_fs sqrt(1 + 16 alpha_fs / pi) и магнитного момента протона mu_p/mu_N = 67/24 даёт безразмерное отношение E_HI / BE_H = (1072/975) alpha_fs^3 sqrt(1 + 16 alpha_fs / pi) (1 + alpha_fs/(2 pi)) / (1 + m_e/m_p)^3 ≈ 4.3491e-7 без подгоночных параметров (+0.675% к спектроскопии HI 21 см)."
status: stable
tags: [claim, theorem, quantum-dynamics, hydrogen, hyperfine-splitting, 21cm, fermi-contact, qed, dqm]
domain: quantum-dynamics
sort: M->T
osn_kind: Theorem
wikidata: "Q844672"
depends_on:
  - claims/15b-fine-structure-alpha-q-sqrt2.md
  - claims/17c-baryon-clique-k3-and-ckm.md
  - claims/electroweak-scale-and-higgs-mass-ladder.md
  - claims/proton-and-electron-mass-ladder.md
  - claims/hydrogen-rydberg-and-lyman-alpha.md
language: ru-RU
generated:
  by: opencode-go/gemini-4-argon
  at: "2026-12-20T19:05:00Z"
---

В основном состоянии $1S_{1/2}$ атома водорода контактное спин-спиновое расщепление Ферми между магнитным моментом электрона $\mu_e = \mu_B\bigl(1 + \frac{\alpha_{\mathrm{fs}}}{2\pi}\bigr)$ и магнитным моментом барионной клики протона $\frac{\mu_p}{\mu_N} = \frac{67}{24}$ ($g_p = \frac{67}{12}$, [17c](17c-baryon-clique-k3-and-ckm.md)) при плотности волновой функции в нуле $|\psi_{1s}(0)|^2 = \frac{1}{\pi a_0^3 (1 + m_e/m_p)^3}$ и отношении масс $\frac{m_e}{m_p} = \frac{24}{325}\,\alpha_{\mathrm{fs}}\sqrt{1 + \frac{16\alpha_{\mathrm{fs}}}{\pi}}$ ([лестница масс](proton-and-electron-mass-ladder.md)) однозначно определяет отношение сверхтонкого кванта $E_{\mathrm{HI}}$ к энергии Ридберга $\mathrm{BE}_{\mathrm{H}}$ ([энергия Ридберга](hydrogen-rydberg-and-lyman-alpha.md)):

$$
\frac{E_{\mathrm{HI}}}{\mathrm{BE}_{\mathrm{H}}}
= \frac{8}{3}\,g_p\,\frac{m_e}{m_p}\,\alpha_{\mathrm{fs}}^2\,\frac{1 + \frac{\alpha_{\mathrm{fs}}}{2\pi}}{\bigl(1 + \frac{m_e}{m_p}\bigr)^3}
= \frac{1072}{975}\,\alpha_{\mathrm{fs}}^3\sqrt{1 + \frac{16\,\alpha_{\mathrm{fs}}}{\pi}}\,\frac{1 + \frac{\alpha_{\mathrm{fs}}}{2\pi}}{\bigl(1 + \frac{m_e}{m_p}\bigr)^3}
\approx 4{,}3491 \times 10^{-7},
$$

чему при якорении к ридберговской спектроскопии водорода без внешних ядерных или радиочастотных подгонок отвечают частота $f_{\mathrm{HI}}^{\mathrm{DQM}} \approx 1430{,}00\text{ МГц}$ и длина волны $\lambda_{\mathrm{HI}}^{\mathrm{DQM}} \approx 20{,}965\text{ см}$ (согласие $+0{,}675\%$ с эталоном $1420{,}4058\text{ МГц}$ / $21{,}106\text{ см}$, целиком определяемое древесной точностью $m_p/m_e$).
