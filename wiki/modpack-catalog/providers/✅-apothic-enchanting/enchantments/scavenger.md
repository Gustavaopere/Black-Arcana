# Scavenger — sorteio adicional de loot

**Dossiê N2 documental — 11/12/2026.** `technical_perk_dossier: 1`; objeto `ENCHANTMENT`; ID **`apothic_enchanting:scavenger`**; provider Apothic Enchanting **1.6.2**, Minecraft 1.21.1/NeoForge. **+0 magias Black Arcana.** `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; nenhuma perk/bridge implementada.

Artefato inspecionado `ApothicEnchanting-1.21.1-1.6.2.jar`,5415666 bytes, SHA-1 **`2623af251d3ddeae1d8e710afa76afe753834bab`**, publisher [CurseForge 1063926/8797650](https://www.curseforge.com/minecraft/mc-mods/apothic-enchanting/files/8797650). Source oficial **`Shadows-of-Fire/Apothic-Enchanting@00fbcf00a2f42701645daf8906e54f67ec65a5dc`** declara 1.6.2; build NeoForge 21.1.187/Placebo 9.9.0/Apothic Attributes 2.4.0, frente ao inventário físico NeoForge 21.1.248/Placebo 9.9.2/Attributes 2.10.1 ([versões][versions]). O JSON desta ficha foi confrontado ao JAR exato; as âncoras abaixo cobrem somente métodos selecionados, sem equivalência integral source↔JAR ou execução física. [Escopo N2](../EXACT-1.6.2-N2-SCOPE.md), [evidência estruturada](../EXACT-1.6.2-N2-EVIDENCE.json).

Após uma morte atribuída a Player, o efeito pode pedir **uma nova rolagem da loot table** da vítima e acrescentar o resultado à coleção de drops do evento. Não clona automaticamente equipamento, XP ou todos os drops já produzidos ([consumer]).

## Identidade e dados

`Ench.Enchantments.SCAVENGER` é ResourceKey de Enchantment; o componente compartilhado `Ench.EnchantEffects.EXTRA_LOOT_ROLL` armazena lista de ConditionalEffect<EnchantmentValueEffect> com contexto **ENCHANTED_DAMAGE**. O recurso Scavenger acrescenta um AddValue linear sem condição adicional própria no JSON ([keys], [effect], [json]).

| Parâmetro | Valor declarado | Unidade / limite |
|---|---|---|
| Nível |1–3 | Teto padrão do recurso, sem certificar overrides de configuração. |
| Chance isolada | `C(L)=0.025+0.025×(L−1)=0.025L` |2.5/5/7.5%; chance do callback, não multiplicador fixo de todos os itens. |
| Slot/item | mainhand; supported `#minecraft:enchantable/sharp_weapon`; primary `#minecraft:enchantable/sword` | Primary orienta seleção; não reduz supported apenas a espadas. Listener consulta getWeaponItem no momento dos drops. |
| Seleção | weight=1; min_cost=`55+50×(L−1)` =55/105/155; max_cost=200 | Metadados de seleção, não mana ou cast time. |
| Bigorna | anvil_cost=10 | Parâmetro nativo de aplicação; custo total de XP depende da operação host. |
| Frequência | No máximo uma chamada extra por entrada deste listener | Sem loop de rolagens proporcionais ao nível nem garantia de sucesso. |

Todos esses defaults vêm do [recurso exato][json]; Scavenger consta em non_treasure ([tags]). Aquisição concreta, tabelas atuais e demais loot modifiers do pack continuam separados.

## Evento e settlement

`dev.shadowsoffire.apothic_enchanting.ApothEnchEvents#drops(LivingDropsEvent)` usa prioridade **LOW**. Exige `e.getSource().getEntity() instanceof Player` e level desse Player no servidor. Não exige fonte direta melee nem identifica a arma que causou originalmente o hit: lê **p.getWeaponItem() agora**, itera seus enchants e aplica `modifyDamageFilteredValue(EXTRA_LOOT_ROLL,ServerLevel,level,weapon,p,source,MutableFloat)` ([consumer], [lambda], [registration]). O handler não exclui vítima Player; não inferir whitelist de mobs por sua descrição pública.

O MutableFloat começa em0. Todos os efeitos desse componente presentes na arma participam; C=.025L só descreve Scavenger isolado. Se acumulado C>0 e `nextFloat()≤C`, instala uma captura temporária vazia, invoca MethodHandle de **LivingEntity.dropFromLootTable(DamageSource,boolean)** com a source atual e boolean **true**, desativa a captura e acrescenta seus ItemEntity ao `e.getDrops()`. Não há clamp local de C; valores>1 de dados/efeitos combinados passam sempre no sorteio usual ([consumer], [lookup]).

Esse caminho não chama dropEquipment, criação de XP ou uma segunda morte, e não garante que a nova rolagem contenha os mesmos itens da primeira. A tabela pode produzir nada. A captura/append acontece dentro de try/catch(Throwable) que registra a falha; **não há finally explícito para restaurar captura se a invocação lançar**. Falha, custom loot e estado de captura exigem QA, sem presumir transação ou rollback.

O mesmo arquivo executa `dropsLowest` em LOWEST: Knowledge of the Ages pode converter os drops reunidos em XP conforme seu contrato. Isso inclui loot acrescentado anteriormente, sujeito aos outros listeners; não dar a Scavenger um segundo bônus de XP independente ([downstream]).

**Âncoras no JAR:** `drops(Lnet/neoforged/neoforge/event/entity/living/LivingDropsEvent;)V`: Player@9/12, side@24/27, weapon@39, iteração@50, C>0@59, RNG@69/branch@79, capture@93, invoke(...,true)@109, capture(null)@121, append@124, catch/log@133–138. Lambda **`lambda$drops$1(Player,LivingDropsEvent,MutableFloat,Holder,int)V`** faz o consumer de EXTRA_LOOT_ROLL. Anotação compilada LOW; classe ApothEnchEvents SHA-256 `4c4b9925b0f08da1e48b643da01cde6cba2fa5f05727f09c419eac793b21f26c`.

## Integração e limites

| Eixo de perk | Superfície | Limite |
|---|---|---|
| Chance/nível | AddValue/ConditionalEffect de EXTRA_LOOT_ROLL | `NATIVE_DATA`; alteração privada por perk `NOT_VERIFIED`. C pode reunir outros efeitos, não há isolador Scavenger no evento. |
| Conteúdo/quantidade | Loot table da vítima com source e boolean true | Autoridade do host/provider/datapack; duplicar coleção em paralelo mudaria o contrato. |
| Autoria/arma | getEntity Player e arma atual no callback | Snapshot da arma/owner histórico e crédito de summon `SEM_HOOK_SEGURO` neste recorte. |
| Custo/alvo/área | Sem desgaste/mana/cooldown próprios; vítima do evento | Sem seleção de área, alcance ou raio adicional. Projétil pode fornecer source, sem parâmetros geométricos próprios. |
| Mastery/depth | Uma morte e uma tentativa extra de loot | Não contar nova tabela, cada ItemEntity ou a conversão posterior como novo cast/kill. Sem token de dedup próprio. |

QA pendente: C=0/fracionário/combinado>1; arma trocada entre hit e drops; Player causal por projétil; vítima com loot vazio/custom; exceptions do MethodHandle/captura; Knowledge of the Ages/looting/global loot modifiers e listeners de mesma prioridade; inventário/drops/XP finais em dedicado. Não se mediu distribuição estatística ou obtenção Survival.

Apothic Enchanting conserva sua identidade, efeitos e pipeline; o host conserva os eventos/operações vanilla descritos. Black Arcana mantém cast, recursos, Corruption/Strain/Arcane Danger, Mastery e WorldEffectPolicy; RPG Skill Tree/Enshrouded só fornecem progressão ou modificadores por contrato explícito. Não reexecutar o efeito para simular parâmetro ausente, copiar estado provider ou premiar cada callback como novo cast.

**Validação e limite N2:** identidade e parâmetros do JSON empacotado, release source e callsites/ABI selecionados foram conferidos estaticamente. O recorte documental está delimitado; QA físico e adapter mutante são eixos separados. Source/metadata indicam MIT, enquanto assets/publisher têm restrições próprias; somente fatos, paráfrases e links imutáveis foram usados, sem importar implementação, traduções ou assets. Defaults não garantem datapacks/config efetivos nem aquisição Survival.

[versions]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/gradle.properties#L3-L21
[json]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/generated/resources/data/apothic_enchanting/enchantment/scavenger.json#L1-L36
[keys]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/Ench.java#L369-L377
[effect]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/Ench.java#L306-L310
[lookup]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/ApothEnchEvents.java#L71-L80
[consumer]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/ApothEnchEvents.java#L119-L141
[lambda]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/ApothEnchEvents.java#L126-L129
[downstream]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/ApothEnchEvents.java#L143-L170
[registration]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/ApothicEnchanting.java#L84-L89
[tags]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/generated/resources/data/minecraft/tags/enchantment/non_treasure.json#L16-L21
