# Stable Footing — mineração sem contato com o chão

**Dossiê N2 documental — 11/12/2026.** `technical_perk_dossier: 1`; objeto `ENCHANTMENT`; ID **`apothic_enchanting:stable_footing`**; provider Apothic Enchanting **1.6.2**, Minecraft 1.21.1/NeoForge. **+0 magias Black Arcana.** `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; nenhuma perk/bridge implementada.

Artefato inspecionado `ApothicEnchanting-1.21.1-1.6.2.jar`,5415666 bytes, SHA-1 **`2623af251d3ddeae1d8e710afa76afe753834bab`**, publisher [CurseForge 1063926/8797650](https://www.curseforge.com/minecraft/mc-mods/apothic-enchanting/files/8797650). Source oficial **`Shadows-of-Fire/Apothic-Enchanting@00fbcf00a2f42701645daf8906e54f67ec65a5dc`** declara 1.6.2; build NeoForge 21.1.187/Placebo 9.9.0/Apothic Attributes 2.4.0, frente ao inventário físico NeoForge 21.1.248/Placebo 9.9.2/Attributes 2.10.1 ([versões][versions]). O JSON desta ficha foi confrontado ao JAR exato; as âncoras abaixo cobrem somente métodos selecionados, sem equivalência integral source↔JAR ou execução física. [Escopo N2](../EXACT-1.6.2-N2-SCOPE.md), [evidência estruturada](../EXACT-1.6.2-N2-EVIDENCE.json).

Quando o jogador está fora do chão, o efeito pode multiplicar a velocidade corrente do evento de mineração por 5. Ele não concede voo, não remove penalidades de água nem substitui o cálculo inteiro de quebra de blocos ([consumer]).

## Identidade e parâmetros

`Ench.Enchantments.STABLE_FOOTING` é ResourceKey de Enchantment. `Ench.EnchantEffects.STABLE_FOOTING` é DataComponentType<Unit>, um marcador persistente sem coeficiente por nível; consumidor busca sua presença no equipamento ([keys], [effect]).

| Parâmetro | Default / unidade | Consumer e limite |
|---|---|---|
| Nível |1 | Marcador; nível maior não multiplica o fator por L. |
| Item/slot | `#minecraft:enchantable/foot_armor`, **feet** | Listener usa runIterationOnEquipment; aplicação válida segue os slots nativos. |
| Gate | `!player.onGround()` **e** `originalSpeed < newSpeed×5` | Comparação estrita no callback; igualdade não passa. |
| Saída | Se algum componente presente, `newSpeed′=newSpeed×5` | Usa valor corrente, não retorna/limita automaticamente ao originalSpeed. Sem soma por número de peças. |
| Seleção/aplicação | weight=2; min_cost=40; max_cost=200; anvil_cost=1 | Metadados do encantamento, sem mana/XP/durabilidade por callback. |

Defaults do [JSON][json]; marcador no [registro][effect]; inclusão em [non_treasure][tags]. Config/table stats/acesso Survival não são inferidos desses valores.

## Consumer e ordem

`dev.shadowsoffire.apothic_enchanting.ApothEnchEvents#breakSpeed(PlayerEvent.BreakSpeed)` tem `@SubscribeEvent` sem prioridade explícita (**NORMAL**). Após o gate de chão/comparação, inicia MutableBoolean=false e itera equipamento; basta um Enchantment cujo `effects().has(STABLE_FOOTING)` para marcar true. Só então multiplica o **newSpeed corrente** por 5 ([consumer], [registration]). Não há guarda de side local; este é cálculo de velocidade do evento, não uma mutação autônoma do bloco no mundo.

A expressão `originalSpeed < newSpeed×5` é a regra observada. Não substituí-la por teste de “voando”, “creative flight” ou `setNewSpeed(originalSpeed)`; saltar/cair também pode satisfazer onGround=false. Não há consulta de bloco válido, ferramenta, raio, chance, custo, cooldown ou status de respiração nesse handler.

O mesmo arquivo tem `breakSpeedLow(PlayerEvent.BreakSpeed)` em **LOW**, para Miner's Fervor; ele pode escrever depois uma velocidade em função da dureza. Portanto o fator deste callback não garante ×5 no valor final do evento com outros modifiers. A ordem entre listeners de mesma prioridade/terceiros também exige QA ([downstream]).

**Âncoras JVM:** `breakSpeed(Lnet/neoforged/neoforge/event/entity/player/PlayerEvent$BreakSpeed;)V` ground@6/9, original@13/new@17/fator@20, comparação@25, iteração@44, setter@66. A lambda **`lambda$breakSpeed$6(MutableBoolean,Holder,int,EnchantedItemInUse)V`** testa marcador@12–15 e marca true@24. Nome `breakSpeed` é **sobrecarregado**: a versão `BlockEvent$BreakEvent` cuida de Chainsaw e não deste efeito. Classe ApothEnchEvents SHA-256 `4c4b9925b0f08da1e48b643da01cde6cba2fa5f05727f09c419eac793b21f26c`.

## Integração e QA

| Eixo | Superfície | Limite |
|---|---|---|
| Presença/slot | Marcador de enchant no equipamento | `NATIVE_DATA`; modificação por perk depende de contrato de equipamento/remoção. Não criar marcador BA espelhado. |
| Fator/gate | Constante5 e comparação hardcoded | Não são campos do marcador; alteração precisa de seam ainda `NOT_VERIFIED`, não de um segundo multiplicador no evento. |
| Resultado de quebra | newSpeed do evento | Não autoriza quebrar bloco, ignorar claims, drops ou WorldEffectPolicy. |
| Cast/dano/geometria | Sem dano, spell, seleção remota ou projétil | **N/A** mana/cooldown/área/tamanho/velocidade de projétil. |
| Mastery/proc-depth | Cálculo pode ocorrer várias vezes durante mineração | Consultar velocidade não é uma quebra aceita ou cast para reward; dedup pela ação real permanece externo. |

QA pendente: solo/salto/queda/água/voo, igualdade e lados do limiar, velocidade fracionária, equipamento válido/removido, Miner's Fervor e outros listeners; valores finais cliente/servidor, bloco protegido e quebra efetiva. Sem afirmação de aplicação física ou aquisição Survival.

Apothic Enchanting conserva sua identidade, efeitos e pipeline; o host conserva os eventos/operações vanilla descritos. Black Arcana mantém cast, recursos, Corruption/Strain/Arcane Danger, Mastery e WorldEffectPolicy; RPG Skill Tree/Enshrouded só fornecem progressão ou modificadores por contrato explícito. Não reexecutar o efeito para simular parâmetro ausente, copiar estado provider ou premiar cada callback como novo cast.

**Validação e limite N2:** identidade e parâmetros do JSON empacotado, release source e callsites/ABI selecionados foram conferidos estaticamente. O recorte documental está delimitado; QA físico e adapter mutante são eixos separados. Source/metadata indicam MIT, enquanto assets/publisher têm restrições próprias; somente fatos, paráfrases e links imutáveis foram usados, sem importar implementação, traduções ou assets. Defaults não garantem datapacks/config efetivos nem aquisição Survival.

[versions]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/gradle.properties#L3-L21
[json]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/generated/resources/data/apothic_enchanting/enchantment/stable_footing.json#L1-L23
[keys]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/Ench.java#L369-L377
[effect]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/Ench.java#L340-L348
[consumer]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/ApothEnchEvents.java#L225-L244
[downstream]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/ApothEnchEvents.java#L246-L263
[registration]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/ApothicEnchanting.java#L84-L89
[tags]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/generated/resources/data/minecraft/tags/enchantment/non_treasure.json#L16-L21
