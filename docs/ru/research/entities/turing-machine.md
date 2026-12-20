# Машина Тьюринга (ФМТ | АМТ)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Entity` (`Object`) · **Домен:** `model-theory` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Представление в сорте M:** [Функциональная полнота Поста на Z/512Z, редукция 3-SAT и ветвление 7^T](../claims/post-completeness-and-3sat-channel-branching.md)
    - **Представление в сорте T:** [Линейная динамика ФМТ в классе P и необратимость макропроекции](../claims/fmt-linear-dynamics-and-projection-irreversibility.md)
    - **Wikidata / Справочники:** [машина Тьюринга (`Q163310`)](https://www.wikidata.org/wiki/Q163310) · [MathWorld](https://mathworld.wolfram.com/TuringMachine.html) · [ProofWiki](https://proofwiki.org/wiki/Definition:Turing_Machine) · [БРЭ](https://old.bigenc.ru/text/mashina-t-iuringa-0191da)

## Предпосылки

- [Двусортная алгебраическая система по А. И. Мальцеву (M -> T)](../definitions/two-sorted-maltsev-model.md)
- [Отсутствие внешней памяти у физической природы](../claims/02a-no-external-memory.md)

**Машина Тьюринга** в двусортной системе $\langle \mathcal{M}, \mathcal{T} \rangle$ выступает в двух формах:


1.  **Физическая машина Тьюринга (ФМТ, сорт $\mathcal{M}$):** конечный локальный вычислитель на $72$-битных ячейках $O_2(3) \times \mathbb{Z}/512\mathbb{Z}$ без внешней памяти и без бесконечной ленты, обладающий функциональной полнотой Поста и линейной прямой динамикой $O(V \cdot N)$.
2.  **Абстрактная машина Тьюринга (АМТ, сорт $\mathcal{T}$):** классическая идеализация с бесконечной внешней лентой и произвольной адресацией, отделённая от ФМТ односторонностью макропроекции и пределами Гёделя–Тарского.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[АМТ]: Абстрактная машина Тьюринга
*[ФМТ]: Физическая машина Тьюринга
