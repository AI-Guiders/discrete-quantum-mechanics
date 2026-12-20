# Вывод двухдугового хордового вронскиана, линейной реконструкции Безу и сохранения двойственного дрейфа

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Двухдуговой хордовый вронскиан Пиллаи, встречная склейка Безу и сохранение двойственного дрейфа нечётного ядра](../claims/two-arc-pillai-wronskian-and-dual-core-drift-splice.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`docs/ru/books/book5-mathematics/ch05.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/books/book5-mathematics/ch05.md)

1.  Умножая $P_1 n_{\mathrm{mid}} - Q_1 n_{\mathrm{start}} = D_1$ на $Q_2$ и $P_2 n_{\mathrm{final}} - Q_2 n_{\mathrm{mid}} = D_2$ на $P_1$ и складывая, исключаем $P_1 Q_2 n_{\mathrm{mid}}$ и получаем $(P_1 P_2) n_{\mathrm{final}} - (Q_1 Q_2) n_{\mathrm{start}} = Q_2 D_1 + P_1 D_2$. При $n_{\mathrm{final}} = n_{\mathrm{start}}$ имеем $C_{\mathrm{tot}} n_{\mathrm{start}} = Q_2 D_1 + P_1 D_2$ и симметрично $C_{\mathrm{tot}} n_{\mathrm{mid}} = P_2 D_1 + Q_1 D_2$, вычитание которых даёт $C_{\mathrm{tot}}(n_{\mathrm{mid}} - n_{\mathrm{start}}) = (P_2 - Q_2) D_1 - (P_1 - Q_1) D_2$.
2.  Подстановка $P_1 n_{\mathrm{mid}} = Q_1 n_{\mathrm{start}} + D_1$ и $Q_2 n_{\mathrm{mid}} = P_2 - \widetilde{D}_2$ в $(P_1 v - Q_2 u) n_{\mathrm{mid}}$ тождественно даёт $v(Q_1 n_{\mathrm{start}} + D_1) - u(P_2 - \widetilde{D}_2)$.
3.  В сумме $(P_{\mathrm{tot}} n_b - Q_{\mathrm{tot}} n_0) + (F_{\mathrm{tot}} n_0 - P_{\mathrm{tot}} n_b)$ член $P_{\mathrm{tot}} n_b$ сокращается, оставляя $(F_{\mathrm{tot}} - Q_{\mathrm{tot}}) n_0$, а сложение и вычитание $S_+$ и $S_d$ при $n_k = 2m_k + 1$ даёт $P_{\mathrm{tot}} - Q_{\mathrm{tot}}$ и $D_{a,b}$ (`book5-mathematics/ch05.md`, Теорема 5.1 и `CollatzPlanetarySplice.lean`).

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
