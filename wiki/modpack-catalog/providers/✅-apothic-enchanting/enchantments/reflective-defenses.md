# Reflective Defenses — defesa por reflexão

**Dossiê N2 documental — 11/12/2026.** `technical_perk_dossier: 1`; objeto `ENCHANTMENT`; ID **`apothic_enchanting:reflective_defenses`**; provider Apothic Enchanting **1.6.2**, Minecraft 1.21.1/NeoForge. **+0 magias Black Arcana.** `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; nenhuma perk/bridge implementada.

Artefato inspecionado `ApothicEnchanting-1.21.1-1.6.2.jar`,5415666 bytes, SHA-1 **`2623af251d3ddeae1d8e710afa76afe753834bab`**, publisher [CurseForge 1063926/8797650](https://www.curseforge.com/minecraft/mc-mods/apothic-enchanting/files/8797650). Source oficial **`Shadows-of-Fire/Apothic-Enchanting@00fbcf00a2f42701645daf8906e54f67ec65a5dc`** declara 1.6.2; build NeoForge 21.1.187/Placebo 9.9.0/Apothic Attributes 2.4.0, frente ao inventário físico NeoForge 21.1.248/Placebo 9.9.2/Attributes 2.10.1 ([versões][versions]). O JSON desta ficha foi confrontado ao JAR exato; as âncoras abaixo cobrem somente métodos selecionados, sem equivalência integral source↔JAR ou execução física. [Escopo N2](../EXACT-1.6.2-N2-SCOPE.md), [evidência estruturada](../EXACT-1.6.2-N2-EVIDENCE.json).

Em um callback de bloqueio, o item em uso pode causar dano mágico à **entidade direta viva** do ataque recebido. O efeito consome durabilidade adicional do escudo; não redireciona a trajetória de um projétil ([evento][consumer]).

## Identidade, parâmetros e fórmula

`dev.shadowsoffire.apothic_enchanting.Ench.Enchantments.REFLECTIVE_DEFENSES` é ResourceKey de Enchantment. O efeito customizado é `Ench.EnchantEffects.REFLECTIVE`, DataComponentType de `ReflectiveComponent`; o record contém `LevelBasedValue procChance` e `reflectRatio`, serializados nas chaves homônimas ([keys], [component-reg], [component]).

| Parâmetro | Default do recurso / unidade | Consumer e limite |
|---|---|---|
| Nível |1–5 | max_level=5 declarado; nível/config efetivos permanecem no sistema nativo ([json]). |
| Equipamento | Supported `#c:tools/shield`; slot `hand` | O listener lê **getUseItem**, não soma todos os escudos equipados ([json], [consumer]). |
| Chance | `p(L)=0.15+0.10×(L−1)` →15/25/35/45/55% | Sorteio `nextFloat()≤p`; sem clamp local adicional. Não usar25% no nível 1 a partir de um comentário genérico ([json], [consumer]). |
| Fração refletida | `r(L)=0.15+0.15×(L−1)` →15/30/45/60/75% | Pedido de dano `D=r(L)×B`, B=`event.getBlockedDamage()` no callback; sem arredondamento inteiro próprio ([json], [consumer]). |
| Seleção/bigorna | weight=2; min_cost=`18×(L−1)`; max_cost=200; anvil_cost=5 | Metadados de seleção/aplicação; não XP/mana cobrado por proc ([json]). |
| Durabilidade | Pedido extra 10 via hurtAndBreak | Só depois de proc e target direto LivingEntity; não condicionado ao boolean de hurt ([consumer]). |

O recurso está no conjunto padrão `minecraft:non_treasure`; isso informa elegibilidade de dados, não uma rota Survival garantida ([tags]).

## Pipeline, autoria e dano

`ApothEnchEvents#block(LivingShieldBlockEvent)` é listener **LOWEST**, registrado no bus de gameplay pelo init do mod. Lê user=entidade do evento, attacker=`DamageSource.getDirectEntity()` e shield=`user.getUseItem()`. Usa `EnchantmentHelper.getHighestLevel(shield,REFLECTIVE)`, obtendo um par componente/nível; não implementa uma soma própria de múltiplos componentes ([registration], [consumer]).

Sem par, retorna. Com par, calcula chance e sorteia antes de testar o tipo do attacker. Se o direto for LivingEntity, cria `user.level().damageSources().indirectMagic(user,user)`, solicita hurt no direto com r×B e depois hurtAndBreak10 na stack em uso, usando o slot da mão usada. O boolean de dano é descartado; dano negado/zero não impede essa solicitação de desgaste. Um projétil direto comum não vivo falha nesse teste, mesmo que o owner original seja jogador; não há fallback para getEntity/owner ([consumer]).

A fonte nova tem user como argumentos direto e causal de indirectMagic. A escola Iron’s/BA não é consultada. O handler não testa amizade/PvP, distância, dano bloqueado>0, `getBlocked()` ou `getOriginalBlock()` nem possui guarda isClientSide local; a emissão/cancelamento/side do evento pertencem ao host. Não assumir sucesso de HP, bloqueio confirmado ou servidor lógico só pelo nome do callback. Não há cooldown, charge ledger ou proc-depth próprio.

**Âncoras no JAR:** `ApothEnchEvents.block(Lnet/neoforged/neoforge/event/entity/living/LivingShieldBlockEvent;)V`: direto@9, item em uso@16, seleção@24, chance calculate@56, comparação@78, indirectMagic@90, tipo vivo@96–99, blockedDamage@144, hurt@148/pop@151, custo10@154 e hurtAndBreak@164. A anotação compilada confirma LOWEST. Classfile SHA-256 `4c4b9925b0f08da1e48b643da01cde6cba2fa5f05727f09c419eac793b21f26c`.

## Integração e verificação pendente

| Eixo de perk | Superfície real | Fronteira |
|---|---|---|
| Chance/ratio/nível | Dados ReflectiveComponent e nível nativo | `NATIVE_DATA`; override individual de perk `NOT_VERIFIED`. Alterar evento geral não isola esta reflexão. |
| Receptor/source | DirectEntity vivo e indirectMagic(user,user) | Troca para owner/projétil, escola ou dano de spell `SEM_HOOK_SEGURO` neste recorte. |
| Custo/frequência |10 durabilidade por tentativa elegível; sem gate temporal próprio | Sem seam comprovado para desconto/cooldown/cap. Não executar um segundo dano refletido. |
| Geometria/cast | Sem raycast, AoE, projectile size/speed, cast time ou mana próprios | **N/A** nesses parâmetros; o contato de bloqueio é contexto do host. |
| Mastery/recursão | Dano derivado com nova source; sem token de cast/depth | Correlação e exclusão de Backlash/hazards continuam por contrato Black Arcana; não contar proc como cast original. |

QA pendente: níveis 1/5 e B fracionário/zero; fonte direta viva/projétil e owner distinto; dano recusado/aliados/PvP; desgaste/Unbreaking/quebra e mão usada; evento cancelado/modificado por terceiros; cliente/dedicado e cadeia derivada. Pedido de dano, HP aceito e desgaste efetivo devem ser medidos separadamente.

Apothic Enchanting conserva sua identidade, efeitos e pipeline; o host conserva os eventos/operações vanilla descritos. Black Arcana mantém cast, recursos, Corruption/Strain/Arcane Danger, Mastery e WorldEffectPolicy; RPG Skill Tree/Enshrouded só fornecem progressão ou modificadores por contrato explícito. Não reexecutar o efeito para simular parâmetro ausente, copiar estado provider ou premiar cada callback como novo cast.

**Validação e limite N2:** identidade e parâmetros do JSON empacotado, release source e callsites/ABI selecionados foram conferidos estaticamente. O recorte documental está delimitado; QA físico e adapter mutante são eixos separados. Source/metadata indicam MIT, enquanto assets/publisher têm restrições próprias; somente fatos, paráfrases e links imutáveis foram usados, sem importar implementação, traduções ou assets. Defaults não garantem datapacks/config efetivos nem aquisição Survival.

[versions]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/gradle.properties#L3-L21
[json]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/generated/resources/data/apothic_enchanting/enchantment/reflective_defenses.json#L1-L34
[keys]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/Ench.java#L369-L377
[component-reg]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/Ench.java#L325-L328
[component]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/enchantments/components/ReflectiveComponent.java#L8-L13
[consumer]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/ApothEnchEvents.java#L197-L214
[registration]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/main/java/dev/shadowsoffire/apothic_enchanting/ApothicEnchanting.java#L84-L89
[tags]: https://github.com/Shadows-of-Fire/Apothic-Enchanting/blob/00fbcf00a2f42701645daf8906e54f67ec65a5dc/src/generated/resources/data/minecraft/tags/enchantment/non_treasure.json#L16-L21
