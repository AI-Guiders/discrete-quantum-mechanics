# Вывод гомоморфизма граничной тройки и достаточности одеяла Маркова

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `biology` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Аддитивный гомоморфизм многокомпонентной внешней среды и достаточность одеяла Маркова](../claims/markov-blanket-environment-homomorphism.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`docs/ru/books/book1-monograph/ch07.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/books/book1-monograph/ch07.md)

1.  Суммы $\sum \mu_e$, $\sum \mu_e C(\Delta\varphi_e)$ и $\sum \mu_e S(\Delta\varphi_e)$ индукцией по длине списка распадаются в сумму по $\mathcal{E}_1$ и $\mathcal{E}_2$, а умножение на $\mu_x$ сохраняет аддитивность по дистрибутивности в $\mathbb{Z}$.
2.  Поскольку $D_{\mathrm{open}}$ и $\Phi_{\mathrm{open}}$ зависят от внешней среды $\mathcal{E}_{\mathrm{env}}$ исключительно через суммы $\Sigma_\mu(\mathcal{E}_{\mathrm{sys}}) + \Sigma_\mu(\mathcal{E}_{\mathrm{env}})$, $\mathcal{Z}_{\mathrm{real}}(\mathcal{E}_{\mathrm{sys}}) + \mathcal{Z}_{\mathrm{real}}(\mathcal{E}_{\mathrm{env}})$ и $\mathcal{Z}_{\mathrm{imag}}(\mathcal{E}_{\mathrm{sys}}) + \mathcal{Z}_{\mathrm{imag}}(\mathcal{E}_{\mathrm{env}})$, равенство граничных троек двух сред влечёт побитовое совпадение $D_{\mathrm{open}}$ и $\Phi_{\mathrm{open}}$ (`Теорема 7.4(2)` и `OntogenyMutagenesis.lean`).

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
