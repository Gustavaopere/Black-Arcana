# Tempting — atração por ferramenta encantada

**Dossiê N2 documental — 11/12/2026.** `technical_perk_dossier: 1`; objeto `ENCHANTMENT`; ID **`apothic_enchanting:tempting`**; provider Apothic Enchanting **1.6.2**, Minecraft 1.21.1/NeoForge. **+0 magias Black Arcana.** `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; nenhuma perk/bridge implementada.

Artefato inspecionado `ApothicEnchanting-1.21.1-1.6.2.jar`,5415666 bytes, SHA-1 **`2623af251d3ddeae1d8e710afa76afe753834bab`**, publisher [CurseForge 1063926/8797650](https://www.curseforge.com/minecraft/mc-mods/apothic-enchanting/files/8797650). Source oficial **`Shadows-of-Fire/Apothic-Enchanting@00fbcf00a2f42701645daf8906e54f67ec65a5dc`** declara 1.6.2; build NeoForge 21.1.187/Placebo 9.9.0/Apothic Attributes 2.4.0, frente ao inventário físico NeoForge 21.1.248/Placebo 9.9.2/Attributes 2.10.1 ([versões][versions]). O JSON desta ficha foi confrontado ao JAR exato; as âncoras abaixo cobrem somente métodos selecionados, sem equivalência integral source↔JAR ou execução física. [Escopo N2](../EXACT-1.6.2-N2-SCOPE.md), [evidência estruturada](../EXACT-1.6.2-N2-EVIDENCE.json).

O efeito faz a verificação de seguimento de um **TemptGoal existente** aceitar uma entidade que carrega o marcador na mainhand. O alcance, movimento e continuidade do seguimento continuam na AI do mob; não há varredura global de animais ou domesticação nesse helper ([consumer]).

## Identidade e defaults

`Ench.Enchantments.TEMPTING` é ResourceKey de Enchantment. `Ench.EnchantEffects.TEMPTING` é DataComponentType<Unit> persistente, sem intensidade/raio por nível ([keys], [effect]).

| Parâmetro | Dado declarado / leitura real | Limite |
|---|---|---|
| Nível |1 | Presença do marcador, sem escala com L. |
| Supported/slots | `#minecraft:hoes`; grupo **hand** | Dado permite mãos, mas o consumer customizado consulta **somente mainhand**. |
| Seleção | weight=5; min_cost=0; max_cost=200 | Não é chance de um animal seguir nem garantia de encantamento gratuito. |
| Bigorna | anvil_cost=1 | Custo de aplicação host, não cobrança por tick de AI. |
| Retorno modificado | Se retorno original=false e marcador na mainhand, retorna true | Se original=true, preserva esse resultado; offhand isolada não ativa esta substituição. |
| Alcance/tempo/velocidade | Não declarados pelo marcador | Pertencem ao TemptGoal/entidade consumidor, sem número universal comprovado nesta ficha. |

O [JSON][json] consta em [non_treasure][tags]. Supported tag e elegibilidade não provam aquisição Survival nem uma whitelist fixa de “animais de fazenda”. Um consumer com TemptGoal pode participar; mobs sem esse goal não recebem um novo goal aqui.

## Mixin e fronteira de AI

`dev.shadowsoffire.apothic_enchanting.mixin.TemptGoalMixin` mira `net.minecraft.world.entity.ai.goal.TemptGoal`, remap=false. Injeta em **shouldFollow no RETURN**, cancellable=true: lê o boolean que já seria devolvido; quando falso, chama `EnchantmentHelper.has(entity.getMainHandItem(),TEMPTING)` e substitui por true se presente. O parâmetro LivingEntity é o candidato avaliado pelo goal; não é uma busca própria por todos os holders no mundo ([consumer]).

Não há guarda de lado própria, query de distância, cheque de espécie, LOS, owner/tame, reprodução, medo, cooldown, comida consumida ou mudança de navegação nesse callback. Isso não remove gates externos de aquisição/continuidade do goal: o hook altera uma resposta localizada. Não transformar “aceita shouldFollow” em sucesso de pathfinding, vínculo de familiar ou controle de AI pelo jogador.

O manifesto required/JAVA_21 inclui TemptGoalMixin entre os mixins comuns. Presença do classfile/manifesto não prova sua aplicação no runtime transformado ou compatibilidade com todo mod de AI ([manifest]). **Âncoras JVM:** `apoth_tempting(Lnet/minecraft/world/entity/LivingEntity;Lorg/spongepowered/asm/mixin/injection/callback/CallbackInfoReturnable;)V`: retorno original@1/4, mainhand@8, marker@11, has@14, true/setReturnValue@21–25. Classfile SHA-256 `8b32d8dca469557c86bd70fed0c68dcdab5f5bb715243dd5eae8b04067f9728c`.

## Engenharia de perks e validação pendente

| Eixo | Superfície | Limite |
|---|---|---|
| Marcador/item | TEMPTING, supported hoes, leitura mainhand | `NATIVE_DATA`; contribuir/remover enchant por perk exige contrato nativo de item, não sombra de state. |
| Alcance/velocidade/número de animais | Não consumidos pelo marcador | `SEM_HOOK_SEGURO` genérico; sem defaults fabricados ou limite de alvos inferido. |
| Alvo/ownership | Candidato de TemptGoal, sem tame/owner | Não concede familiar, summon, breed ou seleção de combat target. |
| Custo/dano/cast | Sem consumo, mana, dano, spell cooldown ou projétil próprios | **N/A** DamageType/área de dano/tamanho/pierce e cast time. |
| Mastery/proc-depth | Consulta booleana de AI, potencialmente repetida | Não é captura, cast ou animal domesticado a premiar por tick. |

QA pendente: ferramenta na mainhand/offhand, retorno vanilla já verdadeiro, candidate sem marcador; espécies/goals reais, distância/medo/path/LOS e mods de AI; reload de enchant/tags e cliente/dedicado. O N2 documenta a substituição booleana comprovada; sucesso de seguimento no pack e hook mutante permanecem separados.

Apothic Enchanting conserva sua identidade, efeitos e pipeline; o host conserva os eventos/operações vanilla descritos. Black Arcana mantém cast, recursos, Corruption/Strain/Arcane Danger, Mastery e WorldEffectPolicy; RPG Skill Tree/Enshrouded só fornecem progressão ou modificadores por contrato explícito. Não reexecutar o efeito para simular parâmetro ausente, copiar estado provider ou premiar cada callback como novo cast.

**Validação e limite N2:** identidade e parâmetros do JSON empacotado, release source e callsites/ABI selecionados foram conferidos estaticamente. O recorte documental está delimitado; QA físico e adapter mutante são eixos separados. Source/metadata indicam MIT, enquanto assets/publisher têm restrições próprias; somente fatos, paráfrases e links imutáveis foram usados, sem importar implementação, traduções ou assets. Defaults não garantem datapacks/config efetivos nem aquisição Survival.

[versions]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/gradle.properties#L3-L21
[json]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/generated/resources/data/apothic_enchanting/enchantment/tempting.json#L1-L23
[keys]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/Ench.java#L369-L377
[effect]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/Ench.java#L340-L348
[consumer]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/mixin/TemptGoalMixin.java#L13-L21
[manifest]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/generated/resources/apothic_enchanting.mixins.json#L1-L29
[tags]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/generated/resources/data/minecraft/tags/enchantment/non_treasure.json#L16-L21
