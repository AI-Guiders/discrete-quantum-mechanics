# Вывод трёх режимов пороговой инволюции на Z_4, буфера 60/64 и противофазного обнуления тока

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `genetics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Трёхрежимный пороговый оператор инволюций на Z_4, синонимический буфер 15/16 и противофазное гашение нечётного тока](../claims/z4-threshold-mutation-regimes-and-counterphase-current-cancellation.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`docs/ru/books/book1-monograph/ch07.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/books/book1-monograph/ch07.md)

1.  Индикаторы $\gamma_{\mathrm{Ti}} = [|\Phi_{\mathrm{env}}| \ge 41]$ и $\gamma_{\mathrm{Tv}} = [|\Phi_{\mathrm{env}}| \ge 128]$ задают побитовую маску $\gamma_{\mathrm{Ti}}(1 - \gamma_{\mathrm{Tv}}) + 2\gamma_{\mathrm{Tv}} \in \{0, 1, 2\}$, поэтому $b \mapsto b \oplus \mathrm{mask}$ является точной инволюцией в каждом из трёх интервалов насыщения. Для стебля `CpG` ($s = 8 - 1 = 7$) дезаминирование первого основания $s \mapsto s \oplus 4$ переводит $7 \leftrightarrow 3$ (`TpG`), а число буферизованных к транзициям третьей позиции кодонов равно $5 \cdot 12 = 60$ из $64$ ($15/16$).
2.  Из нечётности $S(-\Delta\varphi) = -S(\Delta\varphi)$ на главном интервале следует $\mathcal{Z}_{\mathrm{imag}}(\mathcal{E}_{\mathrm{stress}} \mathbin{++} \mathcal{E}_{\mathrm{counter}}) = 0$, что закрывает патологический затвор $\Phi_{\mathrm{open}} = 0$ и переводит окружающие здоровые клетки в режим $|\Phi_{\mathrm{env}}| = 0 < 41$ с нулевым числом мутаций (`Теорема 7.4(2)`, `OntogenyMutagenesis.lean` и `SuperconductorBioCad.lean`).

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
