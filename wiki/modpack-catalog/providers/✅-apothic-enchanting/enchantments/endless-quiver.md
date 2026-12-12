# Endless Quiver

**Dossiê técnico estático — 11/12/2026.** `technical_perk_dossier: 1`; taxonomia `enchantment`; escopo **N2 de identidade e mecânica delimitadas abaixo**. Mutação por perk `NOT_VERIFIED / CONDITIONED`; QA físico `NOT_TESTED`. **+0 spells e +0 novas identidades**: detalha encantamento já pertencente ao inventário do provider.

## Identidade, versão e dados padrão

Provider **Apothic Enchanting**, `mod_id=apothic_enchanting`; registry **`apothic_enchanting:endless_quiver`**, nome de exibição separado do ID. JAR **`ApothicEnchanting-1.21.1-1.6.2.jar`**, versão 1.6.2/MC 1.21.1/NeoForge; inventário histórico e publicação com SHA-1 **`2623af251d3ddeae1d8e710afa76afe753834bab`**, SHA-256 **`652406bc2e4c2d8488c93d35d38202390897e0ec6b4bc60b4813ce2fb6ad69f6`**, 5.415.666 bytes, CurseForge **1063926/8797650**. Source oficial **`Shadows-of-Fire/Apothic-Enchanting@00fbcf00a2f42701645daf8906e54f67ec65a5dc`**. Registro/chave em `dev.shadowsoffire.apothic_enchanting.Ench.Enchantments`; efeito **`minecraft:ammo_use`**. [Chaves][keys], [recurso exato][resource].

O recurso `data/apothic_enchanting/enchantment/endless_quiver.json` tem SHA-256 **`f5676e95f1a7abd3667ddbaad195c612a628150531a85c1cf3bb47e20218846a`** e bytes iguais entre o JAR consultado e o resource gerado do pin. As âncoras de bytecode abaixo foram conferidas no JAR; não equivalem a executar o modpack ou provar reprodutibilidade integral do build. [Escopo comum](../EXACT-1.6.2-N2-SCOPE.md) · [manifesto de evidência](../EXACT-1.6.2-N2-EVIDENCE.json). Prosa é factual/parafraseada; não importa código, assets ou traduções upstream.

| Campo do JSON padrão | Valor |
|---|---|
| Nível máximo / peso | 1 / 1 |
| Custo mínimo de seleção no nível L | 60+0×(L−1) |
| Custo máximo de seleção | 200+0×(L−1) |
| Anvil cost | 10 |
| Itens suportados / slots declarados | `#minecraft:enchantable/bow` / `hand` |

Esses custos são metadados de enchanting/anvil, **não mana, dano, cooldown ou débito por proc**. Tags/JSONs e limites efetivos carregados podem mudar por datapack/config; nível máximo padrão não prova um cap universal dos comandos/modifiers. O resource do provider inclui este ID em `minecraft:non_treasure`; isso não garante uma rota Survival nem a rolagem final de um item. [Dados][resource], [tag][non-treasure].

## Contrato nativo do recurso

O resource contém uma lista de efeitos **minecraft:ammo_use** com operação **minecraft:set**, valor **0.0**, sem condição adicional na entry. É encantamento para **#minecraft:enchantable/bow**, slotgroup hand, max_level1; não é o component custom CRESCENDO nem um setter de charges da besta. `exclusive_set` referencia diretamente **minecraft:infinity**, explicitando a exclusão declarada com Infinity. Nenhum consumer especial de Endless Quiver aparece nas classes Apothic inspecionadas: a avaliação terminal deste efeito é do host Minecraft/NeoForge. [Resource][resource], [bootstrap][bootstrap].

Descrição matemática estática da transformação: para a avaliação deste EnchantmentValueEffect, **ammo_use_out=0**, independentemente do valor anterior recebido pela operação SetValue. Isso documenta o dado solicitado ao mecanismo nativo de uso de munição. **Não certifica** seleção/criação de munição ausente, aplicação a toda bow modded, desgaste, draw/cast time, dano ou regras de pickup; esses são passos distintos do consumidor host e podem coexistir com outros efeitos/mods. Não inferir “nenhuma flecha precisa existir no inventário” só do valor zero.

Não há curva por nível neste efeito, nem método provider de RNG/cooldown/primeiro-hit/dano. Máximo1 e minCost 60 são defaults de aquisição; custo anvil 10 não é custo por tiro. As regras nativas de carregar/disparar e os tipos de ammo continuam host-owned. Enchantment e item equipados não são um cast BA e não devem produzir uma segunda tentativa de tiro ou uma cópia de munição pelo adapter.

## Parâmetros, integração e concepção

| Eixo | Contrato e limite |
|---|---|
| Identidade / exclusão | ENCH key `apothic_enchanting:endless_quiver`; efeito vanilla ammo_use/set 0; exclusive_set Infinity. Resource do JAR é autoridade desta ficha. |
| Escala / custo | L máximo padrão 1; operação constante0, sem custo mana/HP/cooldown local. Durabilidade e condição de possuir ammo **NÃO VERIFICADAS no consumidor terminal nesta ficha**. |
| Alvo / alcance / geometria | Nenhuma seleção de entidade, distância, LOS, projétil específico, raio/speed/lifetime/count declarado no efeito. **N/A nesta operação**. |
| Dano / estado | Não define dano, heal, source, buff ou ledger persistente custom. Inventário/pickup/limpeza são próprios do host, não da identity Endless. |
| Perk / autoria | **A/B / dado nativo reconhecido**, sem API mutadora de munição por jogador certificada. Adapter **CONDITIONED**; não clonar Endless/Infinity ou fabricar ammo como “compensação”. |
| Deduplicação | Tiro da arma→consulta nativa de ammo_use. Não contar a consulta de valor como cast adicional, nem duplicar custos/mastery por projétil descendente. |

Assinatura ocupada: política de uso de munição por encantamento de arco. Uma nova magia requer ação/recursos/targeting distintos, não a mesma operação sob outro nome. Apothic fornece a identidade/dado, Minecraft/NeoForge a execução de arma; RPG mantém progressão contratada e Black Arcana seu runtime.

## Validação N2 e limites separados

O JSON inteiro do JAR corresponde byte a byte ao recurso no pin; `Ench.Enchantments.ENDLESS_QUIVER` fornece a chave e `ApothEnchantmentProvider#bootstrap` emite o efeito vanilla, com exclusão Infinity. No bytecode desse bootstrap: **@899 ENDLESS_QUIVER, @957 INFINITY, @972 AMMO_USE, @983 constructor SetValue**. [Chave][keys], [bootstrap][bootstrap], [manifesto](../EXACT-1.6.2-N2-EVIDENCE.json). **N2 fica delimitado à identidade, parâmetros e operação nativa de munição**, sem atribuir um corpo de método Apothic inexistente à execução vanilla. O bytecode terminal de BowItem/EnchantmentHelper/SetValue do host e QA físico não foram certificados nesta ficha. Próximos testes: sem/com munição normal/especial, creative, Mending/Infinity e outros efeitos ammo_use, arcos modded e pickup real. Essa lacuna não invalida o N2 estático do recurso nem permite promessa de execução integral.

[keys]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/Ench.java#L352-L365
[effects]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/Ench.java#L261-L315
[non-treasure]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/generated/resources/data/minecraft/tags/enchantment/non_treasure.json#L1-L23
[resource]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/generated/resources/data/apothic_enchanting/enchantment/endless_quiver.json#L1-L32
[bootstrap]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/data/ApothEnchantmentProvider.java#L212-L226
