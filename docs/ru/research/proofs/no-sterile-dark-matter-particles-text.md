# Вывод запрета стерильных частиц тёмной материи (D_dark = 0)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `cosmology` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Запрет калибровочно-стерильных частиц тёмной материи (D_dark = 0)](../claims/no-sterile-dark-matter-particles.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`lean/MtCarrier/CosmologyHalo.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/CosmologyHalo.lean)

1.  **Полнота регистра состояния ячейки:** в каждой ячейке решётки $O_2(3)$ амплитуда ограничена снизу вакуумным полом $\mu(x) \ge \mu_{\mathrm{vac}} = 1$ ([09a](../claims/09a-a5-vacuum-floor.md)), а фаза лежит в $\mathbb{Z}/512\mathbb{Z}$ ([04a](../claims/04a-z512-phase-ring.md)). Дополнительных скрытых полей вне $72$-битного регистра ячейки не существует.

2.  **Точное разложение знаменателя $D(x)$:** из $L^1$-тождества [04c](../claims/04c-square-face-l1-identity.md) полная эффективная инерция/гравитационный знаменатель $D(x)$ раскладывается в сумму двух вкладов без остатка:
    $$D(x) = D_{\mathrm{baryon}}(x) + D_{\mathrm{holonomy}}(x),$$
    где $D_{\mathrm{baryon}}$ — локальная амплитудная нагрузка (барионная материя), а $D_{\mathrm{holonomy}}$ — голономный дефицит Бома от фазовых сдвигов на замкнутых плакетах $O_2(3)$.

3.  **Следствие:** остаточный вклад независимого «стерильного» сектора равен $D_{\mathrm{dark}}(x) := D(x) - D_{\mathrm{baryon}}(x) - D_{\mathrm{holonomy}}(x) \equiv 0$. Машинная проверка: `lean/MtCarrier/CosmologyHalo.lean`.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
