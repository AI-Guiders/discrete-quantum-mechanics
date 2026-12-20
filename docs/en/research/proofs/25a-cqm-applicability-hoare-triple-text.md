# Вывод границ применимости CQM из порогов регистра и длинноволнового предела

!!! info "OKF / OSN Passport"
    - **Type:** `Proof` (`Proof`) · **Domain:** `model-theory` · **Sort:** `M->T` · **Status:** `stable` · **Language:** `ru-RU`
    - **Proves:** [Границы применимости непрерывной квантовой механики (CQM)](../claims/25a-cqm-applicability-hoare-triple.md)
    - **Proof kind:** `Text`
    - **File:** [`book/sources/chapters/04-macro.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/04-macro.tex)

Внутри области $P_{\mathrm{CQM}}$ выполняются одновременно четыре условия сходимости дискретной динамики к линейной непрерывной квантовой механике:


1.  условие $\chi = (\Delta x / \lambda)^2 \ll 1$ подавляет квантовое давление Бома ([19](../claims/19-bohm-pressure-lemma.md "")) и старшие разностные производные, оставляя в ведущем порядке гладкое уравнение Шрёдингера–Гинзбурга–Ландау ([19b](../claims/19b-ginzburg-landau-and-nlse.md "")) и стандартный интеграл ВКБ при $u \ll 1$ ([решёточное туннелирование](../claims/lattice-tunneling-arccosh.md ""));
2.  условие $|\Phi| \ge 41$ ($n_E \ge 1$, [11c](../claims/11c-a8-heisenberg-deadband-41.md "")) выводит систему за пределы подпороговой бездиссипативной мёртвой зоны, где детектор не срабатывает ($n_E = 0$);
3.  условие $\rho_q \ll K_P^2 = 4096$ ([11a](../claims/11a-a7-density-ceiling.md "")) обеспечивает линейность фазового вращателя и квадратичную аппроксимацию правила Борна $(A - A_0)^2$ до наступления насыщения Бекенштейна–Паули;
4.  крупномасштабное осреднение прибором $\mathcal{B}_N$ ($N \gg 1$) скрывает тактовую скорость $c_0 = \sqrt{2}\,c$ за изотропным конусом $c$ ([18c](../claims/18c-two-speeds-c0-and-c.md "")).


При выходе за любой из этих четырёх пределов линейный континуальный формализм CQM нарушается, уступая место дискретной механике сорта $\mathcal{M}$.

*[CQM]: Continuous Quantum Mechanics (непрерывная квантовая механика)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[ВКБ]: Приближение Вентцеля–Крамерса–Бриллюэна
