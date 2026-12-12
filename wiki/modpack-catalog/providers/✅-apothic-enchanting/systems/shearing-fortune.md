# Fortuna na tosquia de ovelhas

**Apothic Enchanting 1.6.2 · Nível 2 · contrato técnico estático.**

`ShearsItemMixin.supportsEnchantment` aceita a resposta da superclasse e acrescenta `minecraft:unbreaking`, `minecraft:efficiency` e `minecraft:fortune`. O valor de encantabilidade das tesouras é 15. A possibilidade de obter o encantamento pela mesa ainda depende de elegibilidade primária e seleção. O provider altera o consumo de Fortuna vanilla, sem registrar outra identidade de encantamento.

| Fase | Estado e consumidor |
| --- | --- |
| Entrada | No início de `IShearable.onSheared`, `apoth_handleShearFortune` exige `Sheep` no servidor. Lê o nível efetivo F da stack e grava o inteiro `apoth.sheep_fortune` no dado persistente da ovelha. A assinatura admite jogador nulo. |
| Tosquia | `SheepMixin.apoth_shearFortune` substitui a constante 3 de `Sheep.shear` por `3 + 2 × F`. Para F de 0 a III os valores são 3, 5, 7 e 9. São parâmetros do método hospedeiro. A quantidade de lã entregue depende do sorteio, do caminho de tosquia e dos demais efeitos. |
| Retorno | O segundo callback de `IShearableMixin` aplica [Worker Exploitation](../enchantments/worker-exploitation.md), [Chromatic](../enchantments/chromatic.md) e [Growth Serum](../enchantments/growth-serum.md), nessa ordem, cada qual com seu próprio filtro. A alteração por Fortuna independe dos três marcadores. |

O alvo é uma ovelha por operação. A rotina de Fortuna não adiciona dano, alcance, experiência, gasto de durabilidade ou cooldown próprios. A ação e os custos originais continuam com o host. Os dois callbacks de Fortuna não apagam a chave explicitamente. A próxima entrada elegível sobrescreve o valor. A sequência real com automação, persistência e caminhos que chamam diretamente `shear` requer QA.

Para Mastery, separar o nível da stack, o parâmetro do sorteio e o resultado final da tosquia. A presença de um valor persistido não comprova autoria ou sucesso de uma coleta. Nenhum hook mutador foi validado.

O JAR mostra leitura do nível em @37 e escrita da chave em @47–51 no primeiro callback. O consumidor lê a chave em @7–9 e executa `imul` e `iadd` em @16–17. [Admissão](https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/mixin/ShearsItemMixin.java) · [Callbacks](https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/mixin/IShearableMixin.java) · [Consumidor](https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/mixin/SheepMixin.java) · [Reprodução](../EXACT-1.6.2-N2-SCOPE.md) · [Selo](../EXACT-1.6.2-N2-EVIDENCE.json)
