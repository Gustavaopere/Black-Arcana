# IKeepInventoryEntity — morte, inventário e Curios

**Provider:** Ace's Spell Utils `1.2.7.2-1.21.1` · **tipo:** família de API/runtime compartilhado · **estado:** ✅ contrato técnico estático source-pinned; QA e hooks não homologados.

## Identidade técnica e fonte

- [`IKeepInventoryEntity.java`](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/entity/mobs/IKeepInventoryEntity.java) — `entity/mobs/IKeepInventoryEntity.java`
- [`AcesSpellUtilsServerEvents.java`](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/events/AcesSpellUtilsServerEvents.java) — `events/AcesSpellUtilsServerEvents.java`
- [`ASAttachmentRegistry.java`](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/registries/ASAttachmentRegistry.java) — `registries/ASAttachmentRegistry.java`
- [`PlayerMixin.java`](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/mixins/server/PlayerMixin.java) — `mixins/server/PlayerMixin.java`

Pin oficial: `AceTheEldritchKing/Aces_Spell_Utils@a0b2f4c2fcfa938c8e47239279c77c2ef82647ac`. Artefato registrado na modlist: `aces_spell_utils-1.2.7.2-1.21.1.jar`, SHA-1 `8cbcd535a0b19bef49504c0b5ecafcbcd1cb1cca`; **paridade de bytecode não comprovada nesta tranche**.

## Fluxo causal, estado e parâmetros

`IKeepInventoryEntity` declara `range = 128`. Em `LivingDeathEvent` de `ServerPlayer`, Ace consulta `LivingEntity` numa caixa `entity.getBoundingBox().inflate(IKeepInventoryEntity.range * 2)` e, para cada marcador encontrado, grava `keep_inv_on_death = !gamerule keepInventory`. Não há teste explícito adicional de alive, owner, aliado, linha de visão ou causador da morte; `killer` é lido e não usado. Se não encontrar marcador, não há ramo que zere flag anterior ([morte][keep-death]).

A attachment Boolean começa false, usa `Codec.BOOL` e `copyOnDeath()`. XP é cancelado e Curios recebe override `ALWAYS_KEEP` com predicado universal quando `ServerPlayer` tem flag true. O mixin cancela `Player.dropEquipment` no HEAD sob a mesma flag. Essas etapas reconsultam a flag, sem refazer proximidade ou gamerule ([attachment][keep-attachment], [XP/Curios][keep-drops], [mixin][keep-mixin]).

`PlayerEvent.Clone` exige morte e original `ServerPlayer` com flag true; substitui o inventário do novo pelo original, copia `experienceLevel`, `totalExperience`, `experienceProgress` e score, e remove attachment dos dois. A cópia explícita de inventário/XP é distinta de `copyOnDeath` da flag; os handlers não declaram prioridade especial nem transação entre marcação, drops e clone ([clone][keep-clone]).

## Targeting, geometria, custos e duração

Jogador morto e entidades `IKeepInventoryEntity` próximas; a busca observada é AABB inflado 256 blocos em cada direção, não prova de raio euclidiano de 128.

Não há **um registro de `AbstractSpell` próprio** para esta família de helpers. Mana, cooldown, duração, spell level, raio de efeito, damage type, projectile size e consumo dependem da classe consumidora ou de Iron's; somente os parâmetros concretamente declarados acima pertencem ao helper.

## Limites de integração e segurança

Lifecycle/reatribuição e perda de itens devem ser testados em death + clone + respawn + multiplayer; incluir flag anterior sem marcador, gamerule true, eventos cancelados e ordem de Curios/clone no host. Não fazer segunda cópia, cancelar drops duas vezes ou assumir que `range` é distância efetiva radial. Não interpretar como resurrection/cast.

**Black Arcana** permanece autoridade sobre seus próprios casts, domains, rituais, Strain, Corruption e WorldEffectPolicy; **Iron's** permanece autoridade de recursos/casting host; **RPG Skill Tree** apenas de progressão/gates por contrato comprovado. Não duplicar execução de provider. O `build.gradle` do source fixa a dependência Iron's `3.16.2`; o pack informa `3.16.4`. Não há comprovação de compilação/teste desse conjunto de versões.

**Evidência/QA:** `source_pinned=true`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`. Faltam confronto com JAR instalado, contrato host 3.16.4, ordenação dos eventos, datapack/config e QA cliente/servidor. **+0 magias semânticas, contrato estático delimitado registrado no ledger.**

[keep-death]: https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/events/AcesSpellUtilsServerEvents.java#L817-L840
[keep-attachment]: https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/registries/ASAttachmentRegistry.java#L12-L16
[keep-drops]: https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/events/AcesSpellUtilsServerEvents.java#L758-L785
[keep-mixin]: https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/mixins/server/PlayerMixin.java#L11-L22
[keep-clone]: https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/events/AcesSpellUtilsServerEvents.java#L787-L815

## Contrato técnico estático — revisão 05/12/2026

- **Identidade:** IKeepInventoryEntity (interface marcador, int range=128) e família nativa de callbacks em AcesSpellUtilsServerEvents; não há entity type ou spell criado pela interface.
- **Causalidade e consumidor:** keepInvEntityPlayerDeathEvent(LivingDeathEvent): para ServerPlayer, calcula !RULE_KEEPINVENTORY e consulta getEntitiesOfClass(LivingEntity.class, boundingBox.inflate(range*2)); para cada marcador escreve a flag. keepInvEntityExpDropEvent(LivingExperienceDropEvent) cancela XP, keepInvEntityCurioDropRulesEvent(DropRulesEvent) adiciona ALWAYS_KEEP para todo stack, PlayerMixin cancela dropEquipment se flag true. keepInvEntityPlayerCloneEvent(PlayerEvent.Clone) exige isWasDeath e original ServerPlayer com flag true, copia dados e remove flags.
- **Parâmetros:** range=128, inflate=256 em cada direção do AABB original; sem distância euclidiana, contagem mínima além de um marcador, cooldown, consumo ou chance. Se não há marcador, flag anterior não é limpa pelo death handler; se há e gamerule=true, escreve false.
- **Targeting:** Jogador morto ServerPlayer e LivingEntity próximas no mesmo level pela consulta AABB, sem owner, aliança, LoS ou filtro adicional de vida no corpo Ace. Killer lido mas não consumido.
- **Custos:** N/A custos mágicos, cooldown, dano e cura; efeito consiste em pedidos de cancelamento de drops, retenção de Curios e cópia de inventário/XP/score.
- **Estado e autoria:** Boolean serializado, default false, copyOnDeath. Clone substitui inventário (não acrescenta), copia experienceLevel, totalExperience, experienceProgress e score, remove flags em novo e original. Callbacks não declaram prioridade especial; não se presume atomicidade, ordem de terceiros ou itens/XP efetivamente preservados.
- **Integração:** Pontos observáveis: interface, attachment, death/drop/clone callbacks e mixin nativo; não criar segundo pipeline de preservação, inferir propriedade do marcador ou deduplicar ficticiamente. Escopo estático é a cadeia de pedidos do Ace; ordem efetiva e conflitos pertencem ao host/QA. `NO_MUTATION`, fail-closed.
- **Reprodução:** fontes oficiais da revisão `a0b2f4c2fcfa938c8e47239279c77c2ef82647ac`: [IKeepInventoryEntity.java](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/entity/mobs/IKeepInventoryEntity.java), [ASAttachmentRegistry.java](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/registries/ASAttachmentRegistry.java), [AcesSpellUtilsServerEvents.java](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/events/AcesSpellUtilsServerEvents.java), [PlayerMixin.java](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/mixins/server/PlayerMixin.java), [aces_spell_utils.mixins.json](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/resources/aces_spell_utils.mixins.json), [neoforge.mods.toml](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/templates/META-INF/neoforge.mods.toml). SHA-256 dos arquivos confrontados com [manifesto](../SOURCE-CATALOG-MANIFEST-1.2.7.2.json). Minecraft 1.21.1 / NeoForge 21.1.250 (modlist #001) / Java 21; mod `aces_spell_utils`, release `1.2.7.2-1.21.1`, JAR `aces_spell_utils-1.2.7.2-1.21.1.jar`, SHA-1 `8cbcd535a0b19bef49504c0b5ecafcbcd1cb1cca`, SHA-256 publisher `da3ec5f0201ff87d52df0d952b8ed379e77b8a5d98666558ec4bea0805fe97be` conforme [proveniência existente](../EVIDENCE-AND-PROVENANCE.md). Grau PINNED_SOURCE_WITH_RELEASE_SHA_ONLY; sem alegar equivalência binária, transformação física do mixin, ordem efetiva de eventos ou QA. `physical_qa=NOT_TESTED`, `mutating_hook=NOT_VERIFIED`.
