# Вывод закона сохранения связи |E_bond| + |J_rxn| = 128 b mu_x mu_y и закона Гесса

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `chemistry` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [22d. Химическая связь, седло переходного состояния |A^‡| = 128 и закон Гесса](../claims/22d-chemical-bond-saddle-128-and-hess-law.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`lean/MtCarrier/ChemicalBonding.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ChemicalBonding.lean)

По лемме [04c](../claims/04c-square-face-l1-identity.md "") для любого целого сдвига $A \in \mathbb{Z}$ выполняется точное $\ell_1$-тождество $|C(A)| + |S(A)| = 128$. Умножая обе части на $b\,\mu_x\mu_y > 0$, получаем закон сохранения:


$$
\bigl|\mathcal{E}_{\mathrm{bond}}(A)\bigr| + \bigl|\mathcal{J}_{\mathrm{rxn}}(A)\bigr| = b\,\mu_x\mu_y\,\bigl(|C(A)| + |S(A)|\bigr) = 128\,b\,\mu_x\mu_y.
$$


При $|A| < 128$ имеем $C(A) = 128 - |A| > 0$ (связывание), при $|A^\ddagger| = 128$ проекция связывания обнуляется ($C(128) = 0$) при максимальном токе ($S(128) = 128$), а при $|A| \in (128, 256]$ имеем $C(A) < 0$ (антисвязывание).


На замкнутом каталитическом цикле по всему $512$-периодическому кольцу ([04a](../claims/04a-z512-phase-ring.md "")) суммарная энтальпия телескопически сокращается в силу $\mathcal{E}_{\mathrm{bond}}(512) = \mathcal{E}_{\mathrm{bond}}(0)$:


$$
\sum_{\varphi = 0}^{511} \bigl(\mathcal{E}_{\mathrm{bond}}(\varphi + 1) - \mathcal{E}_{\mathrm{bond}}(\varphi)\bigr) = \mathcal{E}_{\mathrm{bond}}(512) - \mathcal{E}_{\mathrm{bond}}(0) = 0.
$$
