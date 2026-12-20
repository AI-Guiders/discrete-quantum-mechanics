# Вывод переключения затвора в инкапсулированном 3D-автомате

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `chemistry` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Открытие каталитических ворот в инкапсулированном 3D-автомате](../claims/encapsulated-3d-catalytic-gate.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`lean/MtCarrier/NuclearShells.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/NuclearShells.lean)

Для центрального узла с $\mu_{\mathrm{center}} = 13$ ($\mu_{\mathrm{center}}^2 = 169$) в $12$-лучевом окружении кубооктаэдра $O_2(3)$:


1.  в инертном растворителе ($\varphi_{\mathrm{env}} = 41$, $C(41) = +87$, $S(41) = +41$) все $12$ продольных вкладов положительны и складываются с полом $\varepsilon(3) = 8192$ и барьером узла $128 \cdot 169 = 21\,632$:


$$
D_{\mathrm{uncat}}(13) = 8192 + 128 \cdot 169 + 12 \cdot 169 \cdot 87 = 206\,260, \qquad
|\Phi_{\mathrm{raw}}| = \left\lfloor \frac{64 \cdot 12 \cdot 169 \cdot 41}{206\,260} \right\rfloor = 25 < 41,
$$


   поэтому пороговый затвор остаётся закрытым ($\Phi_{\mathrm{gate}} = 0$);


2.  в полости катализатора ($\varphi_{\mathrm{env}} = A_{\mathrm{coh}} = 139$, $C(139) = -11$, $S(139) = +117$) $12$ отрицательных вкладов $12 \cdot 169 \cdot (-11) = -22\,308$ компенсируют собственный барьер $21\,632$:


$$
D_{\mathrm{cat}}(13) = 8192 + 21\,632 - 22\,308 = 7\,516, \qquad
|\Phi_{\mathrm{gate}}| = 160 > Q_\square = 128,
$$


   что за $t = 1$ такт переводит центр за седло переходного состояния ($C(\Phi_{\mathrm{gate}}) = 128 - 160 = -32 < 0$).

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
