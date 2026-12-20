# Вывод томографического баланса D_baryon - delta K и обращения 4D-каскада при N_nil^3 = 0

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `lattice-geometry` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Четырёхканальная голономная томография сред и обращение 4D-нильпотентного томографа без деления](../claims/four-channel-nilpotent-holonomy-tomography.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`docs/ru/books/book3-engineering/ch07.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/books/book3-engineering/ch07.md)

1.  Подставляя $\mathcal{C}_3(A_{\mathbf{x}\mathbf{y}}) = 128 - |A_{\mathbf{x}\mathbf{y}}|$ в $\zeta_{\mathrm{real}}(\mathbf{x}) = \sum_{\mathbf{y}} \mu_{\mathbf{x}}\mu_{\mathbf{y}}\mathcal{C}_3(A_{\mathbf{x}\mathbf{y}})$, получаем $D(\mathbf{x}) = \varepsilon(3) + 128\mu_{\mathbf{x}}^2 + 128\sum_{\mathbf{y}}\mu_{\mathbf{x}}\mu_{\mathbf{y}} - \sum_{\mathbf{y}}\mu_{\mathbf{x}}\mu_{\mathbf{y}}|A_{\mathbf{x}\mathbf{y}}|$, где дополнительных слагаемых вне $\mu$ и $A$ нет ($D_{\mathrm{dark}} \equiv 0$).
2.  Для прямого $2\times$-оператора $y = (2s_0 + s_1,\; 2s_1 + 2s_2,\; 2s_2,\; 2s_3)$ обратные формулы $(12y_0 - 6y_1 + 6y_2)/24 = s_0$, $(12y_1 - 12y_2)/24 = s_1$, $12y_2/24 = s_2$, $12y_3/24 = s_3$ восстанавливают $(s_0, s_1, s_2, s_3)$ тождественно для всех целых входов (`book3-engineering/ch07.md` и `HardwarePhotovoltaics.lean`).

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
