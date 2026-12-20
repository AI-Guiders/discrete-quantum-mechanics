# Вывод гидродинамического предела Навье–Стокса в сорте T

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `quantum-dynamics` · **Сорт:** `M->T` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Гидродинамический предел Навье–Стокса в сорте T](../claims/navier-stokes-hydrodynamic-limit.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`docs/ru/making-of/vol2-floors/ch01.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol2-floors/ch01.md)

В разложении Маделунга $\Phi = \sqrt{\rho}\,e^{iS/\hbar}$ уравнения движения для плотности $\rho$ и скорости $\mathbf{v} = \nabla S / m_{\mathrm{eff}}$ совпадают с квантовым уравнением Эйлера, отличающимся от классической гидродинамики только добавкой градиента квантового давления Бома $\partial_x Q_{\mathrm{Bohm}}$. По [лемме Бома](../claims/19-bohm-pressure-lemma.md "") $|Q_{\mathrm{Bohm}}| = O(\eta\chi)$, откуда $|\partial_x Q_{\mathrm{Bohm}}| = O(\chi/\lambda) \to 0$ при $\chi \to 0$.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
