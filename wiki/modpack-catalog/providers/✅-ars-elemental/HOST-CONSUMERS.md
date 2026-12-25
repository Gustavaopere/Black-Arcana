# Ars Elemental 0.7.12.1 — custo, seleção e dano nos hosts

Ars Elemental `ars_elemental-1.21.1-0.7.12.1.jar` · SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21.

✅ `STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · fail-closed.

[Artefatos e comandos](ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md). Os offsets indicam instruções locais ao método. As rotinas observadas são anteriores às transformações do servidor. O resultado de um evento pode ser vetado ou alterado pelo restante do pack.

## Magia e mana

Ars Nouveau 5.14.0 mantém duas representações. `AbstractSpellPart.<init>` @56–103 adiciona a parte ao conjunto da escola e a escola à lista da parte. `SpellSchool.isPartOfSchool` @0–63 testa o conjunto próprio e os de cada subescola **direta**, retornando na primeira correspondência. `SpellSchools.<clinit>` @121–150 compõe `ELEMENTAL` com Air, Earth, Fire e Water.

`SpellResolver.getCastStats` @4–48 usa o método de cast. `resume` @121–218 refaz a leitura para a parte habilitada que não seja augment. `SpellStats$Builder.addItemsFromEntity` @6–105 lê os Curios vestidos e `LivingEntity.getAllSlots()` do caster desembrulhado. `build` @0–178 aplica augments, depois chama `ISpellModifierItem.applyItemModifiers` por unidade de cada pilha modificadora, e publica `SpellModifierEvent`. Não há deduplicação por família nesse laço.

`Events.focusDiscount(SpellCostCalcEvent)` @0–107 requer Player no servidor. `ISchoolFocus.getFirstFocus` @0–97 lê o primeiro foco nas mãos em ordem de `InteractionHand.values()` ou, na ausência, o primeiro Curio. Basta uma parte compatível na lista. Não retoma a busca se falhar. Para custo base 41, atual 35 e desconto de 25%, trunca 24,75 para 24.

`SpellResolver.getResolveCost` e `getExpendedCost` @0–66 calculam separadamente `C − ManaUtil.getPlayerDiscounts(...)`, publicam respectivamente `SpellCostCalcEvent$Pre` e `$Post` e aplicam `max(0,currentCost)`. O assinante da classe base pode atender às duas consultas. `expendMana` @8–44 retorna cedo para `TileCaster` do tipo `TURRET` e nos demais casos delega o valor recalculado ao caster. Prévia e liquidação não constituem dois débitos.

`ElementalArmor.getDefaultAttributeModifiers` @113–166 acrescenta 0,15 por peça ao atributo de desconto da escola. Se a injeção de `ManaDiscountMixin.getPlayerDiscounts` @1–218 de Sauce for aplicada, para jogador que não seja FakePlayer soma a parcela inteira do atributo global e, por ocorrência de parte, `ceil(getCastingCost() × min(1, soma dos descontos de suas escolas))` para soma não nula. O `IElementalArmor.getDiscount` de Sauce que calcula 0,2 por parte não é `IManaDiscountEquipment.getManaDiscount`, cujo default em Ars Nouveau retorna 0. Não adicionar os 20% por analogia com a subclasse de outro addon.

`ModItems.ArmorProp` inicia `ARMOR_PERKS` em tier 0. `ArsNouveauRegistry.makePerkList` @0–7 repete a grade nos tiers 0 a 3. O tier mínimo declarado é 2. `ArmorPerkHolder.getSlotsForTier` lê e ordena a grade por valor e `PerkUtil` associa instâncias da pilha aos slots. A lista padrão de atributos pode ser substituída por componente ou alterada pelo evento NeoForge. `ElementalArmor.getDefaultAttributeModifiers` @2/56/110 usa os mesmos pares de atributo e ID de mana de `AnimatedMagicArmor`, que `ItemAttributeModifiers.withModifierAdded` substitui. Não somar os valores ancestrais. Os máximos configuráveis de mana e regeneração são respectivamente 10.000 e 100. `ArmorItem$Type` vanilla usa durabilidade base 11/16/15/13, na ordem cabeça, torso, pernas e pés. Em `AAMaterials`, as lambdas 0–2 definem defesa e 4–26 os materiais.

## Dano e poder

## Poder, defesa e dano confirmado

`Sauce.<init>` @125–140 registra `DamageEventHandler` e `AttributeEventHandler` no barramento NeoForge. `AttributeEventHandler.<clinit>` @90–162 liga poder, defesa e desconto a Air, Water, Earth, Fire e Elemental. Os seguintes caminhos distinguem atributos, composição e tipo de dano.

1. Em `SpellModifierEvent`, `empowerBySchool` @0–109 visita a lista `spellPart.spellSchools` e as subescolas de cada entrada, exceto que `ELEMENTAL` não se expande nessa etapa. `empowerSchool` @0–66 soma via `addDamageModifier` o valor não nulo e diferente de zero do atributo do caster quando disponível. O laço não forma um conjunto de escolas únicas.
2. Exemplo ligado a Earth, `EffectCrush.getSchools` @7, `buildConfig` @7–16 e `onResolveEntity` @0–89. O dano encaminhado a `attemptDamage` é `DAMAGE × (alvo submerso ? 3 : 1) + AMP_VALUE × amplificação`, com defaults 3 e 1. A triplicação incide na base. Um foco de Earth compatível com buff 1 acrescenta 2 nesse exemplo antes do modificador de dano.
3. No contrato padrão `IDamageEffect.canDamage` @0–47, aliados do caster e alvos vivos com saúde ≤ 0 são recusados. `attemptDamage` @9–81 soma o modificador de dano e `SPELL_DAMAGE_BONUS` se presente ao valor do efeito, além de `randomRolls` quando configurado. Em @110–219 publica `SpellDamageEvent$Pre`, relê fonte e valor, rejeita dano não positivo ou cancelamento e exige `Entity.hurt` verdadeiro para publicar `$Post`. O valor publicado ainda não mede a variação líquida da vida.
4. `AttributeEventHandler.elementalDefense` @0–256, no `Pre`, exige alvo vivo e presença de `ELEMENTAL_RESISTANCE` para a parcela escolar. Reúne escolas cujo mapeamento em `SauceTags.SCHOOL_TO_DAMAGE_TYPES` corresponde à fonte, expandindo as subescolas exceto para `ELEMENTAL`. Com um `HashSet` aplica uma vez por escola o fator `2^(−R/100)` para resistência efetiva R. Um dano de fogo pode acionar tanto Fire quanto Elemental. Em @256–292, separadamente, multiplica por `1 − SPELL_RESISTANCE` se aplicável. `critChanceAndDamageMultiplier` @0–132, no mesmo evento, usa `SPELL_DAMAGE_MULTIPLIER` para jogador que não seja `FakePlayer`. Com crítico ativo e atributos presentes, `nextDouble() < SPELL_CRIT` leva ao fator `1 + SPELL_CRIT_DAMAGE`. Não atribuir todos esses fatores a uma peça específica.

## Efeitos herdados de foco e bangle

Os métodos abaixo são assinantes de Ars Elemental 0.7.12.1. `ISchoolProvider.getSchools` @0–38 reúne escola principal e bases diretas em conjunto. `ISchoolFocus.getFociSchools` @0–160 usa diretamente as escolas de uma entidade `ISchoolProvider` ou reúne os focos das duas mãos e do primeiro Curio compatível. `ISchoolBangle.getBangles` @0–119 coleta todos os Curios compatíveis de um jogador no servidor, sem repetir a escola. `CompatUtils` de Sauce usa `findFirstCurio` @36 e `findCurios` @40 nesses dois casos. Assim, segurar um bangle como modificador de estatísticas não basta para ativar os efeitos de bangle equipado.

- **Bangle no ataque.** `DamageEvents.banglesSpecials(LivingIncomingDamageEvent)` @0–315 exige `DamageSource.getEntity()` jogador distinto da vítima. Um `ISummon` da própria pessoa por `getOwnerAlt()` causa retorno antecipado. Sem filtro local de magia, tipo de dano ou probabilidade, Fire **define** 100 ticks de fogo, Water **soma** 100 a `ticksFrozen` e Earth solicita `SNARE_EFFECT` 60 ticks, amplificador 0. `SnareEffect.<init>` @10–22 configura velocidade de movimento −1 `ADD_MULTIPLIED_TOTAL`. Air não tem ramo ofensivo aqui. O evento chega antes da confirmação de dano.
- **Bangle na defesa.** Em @442–515 o mesmo handler solicita cancelamento para vítima jogador com bangle Earth quando a fonte é `CACTUS`, `SWEET_BERRY_BUSH` ou `SOURCE_BERRY_BUSH`. `ISchoolBangle.hasBangle` @0–115 inclui bases e exige lado servidor.
- **Foco na cura e no dano.** `DamageEvents.handleHealing` @0–62, prioridade `LOW`, multiplica a cura de jogador com Earth por 1,5 e depois pode cancelá-la se houver `FROZEN`. `preReductionDamageTweaking` @91–329, também `LOW`, consulta os focos do causador vivo quando a vítima é jogador ou `EntityMageBase`. Water multiplica o valor atual por 1,25 para `IS_FREEZING` com congelamento da vítima > 75%. Air multiplica por 1,25 para `IS_FALL` com `LEVITATION` na vítima. Separadamente, `DamageEventHandler.elementalDamageReduction` de Sauce @723–758 multiplica por 0,2 em `FLY_INTO_WALL` contra jogador com foco Air.
- **Imunidade específica.** `DamageEvents.bypassDmgInv` @0–326 exige causador jogador, invulnerabilidade original e foco Fire contra alvo imune a fogo sob `IS_FIRE` ou Air contra tipo imune a queda sob `IS_FALL`. Para a correspondência, preserva o veto se o alvo foi removido ou se o alvo é invulnerável e a fonte não ignora invulnerabilidade nem é de jogador criativo. Nos demais casos solicita `setInvulnerable(false)`. A aceitação posterior ainda depende do host.
- **Montaria.** `SummonEvents.summonedEvent` @0–27 e @105–546, prioridade `HIGH`, para `SummonHorse` e `ServerPlayer` no servidor, tenta substituir por `SummonDolphin` (Water), `SummonStrider` (Fire) ou `SummonCamel` (Earth). Ao chegar ao primeiro ramo aplicável sai do laço, mesmo se faltar UUID de dono. A iteração por conjunto não estabelece prioridade entre bases. Com UUID, descarta o cavalo, muda `event.summon`, tenta inserir e dispara o critério sem verificar o retorno de `addFreshEntity`.
- **Lobo.** `SummonEvents.summonPowerup` @0–347 em `LivingDamageEvent$Pre` exige fonte `ISummon`, vítima em `ServerLevel` e dono jogador via `getOwner`. Para `SummonWolf`, percorre os focos do dono e solicita por escola, no alvo, 100 ticks de fogo (Fire), `FREEZING_EFFECT` 100/1 (Water), `SHOCKED_EFFECT` 100/1 (Air) ou veneno 100/0 (Earth). A adição de `SUMMON_POWER` @52–67 precede a filtragem de lobo. Sauce também tem uma adição em `DamageEventHandler.empowerEntitiesBySchool` @64–118. Medir a composição dos handlers antes de atribuir o dano ao foco.
- `FreezingEffect.applyEffectTick` @0–22 a cada tick grava `min(limiar de congelamento + 3, ticksFrozen + 3 + amplificador)`. `ShockedEffect.applyEffectTick` @0–155 conta as pilhas de armadura e mãos com a capability `EnergyStorage.ITEM`. Quando a contagem é positiva, pede dano `lightningBolt` igual a `20 × contagem × (amplificador + 1)` por tick, sem transportar explicitamente o dono do lobo. Não inferir autoria de Mastery nem dano aceito por tick.

## Absorção por conjunto e dano recebido

`ArsElemental.<init>` @57 → `ArsNouveauRegistry.init` @12 → `linkDamageResistances` @0–54 associa as quatro escolas elementares às tags de **Sauce**. `SauceTags.<clinit>` @178–298 também usa essas tags para a defesa por atributo. As tags `ars_elemancy:*_damage` não determinam este cálculo. Conteúdo base de `data/sauce/tags/damage_type/`, sujeito aos datapacks ativos, com IDs Minecraft por padrão e `?` para IDs opcionais.

| Tag | Sauce 0.0.77.116 | Adições de Ars Elemental |
|---|---|---|
| `fire_damage` | `dragon_breath`, `explosion`, `player_explosion`, `fireworks`, `#is_fire` | `?ars_elemental:hellfire` |
| `water_damage` | `trident`, `magic`, `#is_freezing`, `#is_drowning` | `?ars_elemental:water_jet`, `?ars_elemental:cavitation` |
| `air_damage` | `fall`, `fly_into_wall`, `sonic_boom`, `#is_lightning`, `?ars_nouveau:windshear` | `?ars_elemental:beheading` |
| `earth_damage` | `falling_block`, `falling_stalactite`, `stalagmite`, `cactus`, `falling_anvil`, `sting`, `sweet_berry_bush`, `#neoforge:is_poison`, `?ars_nouveau:crush`, `?ars_nouveau:sourceberry_bush` | nenhuma no arquivo publicado |

O handler de Sauce `DamageEventHandler.elementalDamageReduction(LivingIncomingDamageEvent)`, prioridade `LOW`, aplica uma segunda mecânica, distinta do cálculo de resistência em `SpellDamageEvent$Pre`.

1. @34–271 percorre as armaduras `IElementalArmor` da vítima. `IElementalArmor.fillAbsorptions` @2–48 incrementa a chave da escola quando `doAbsorb` confirma correspondência da fonte com a tag registrada. O handler conta cada peça elegível **uma vez** por categoria. Para L leves, M médias e H pesadas com ao menos um acerto, `P=floor(0,5L + M + 1,5H)`.
2. @273–533, para jogador com absorção, fonte fora de `BYPASSES_ENCHANTMENTS` e **exatamente quatro** correspondências na escola, aplica as condições da tabela abaixo. Os testes são independentes.
3. @533–723, no mesmo ramo e com `invulnerableTime ≤ 10`, L ≥ 2 solicita `SPELL_CRIT_UP` e M ≥ 2 solicita `DISCOUNT_MANA`, ambos por 200 ticks e amplificador `floor(quantidade/2) − 1`. `ModRegistry.lambda$static$46/47` de Sauce @13–28 associa respectivamente `SPELL_CRIT` +0,15 aproximado e `MANA_DISCOUNT` +15, por `ADD_VALUE` na definição base.
4. Se também P ≥ 2, solicita `MANA_REGEN_EFFECT` por 200 ticks, amplificador 0. Havendo capability de mana e (H ≥ 2 ou P ≥ 4), pede `G=danoOriginal × P` de mana. `ManaCap.addMana` @0–15 delega a `setMana` @0–64, que limita a [0, máximo]. Com H ≥ 3 e excedente positivo `E=G + saldoAnterior − máximo`, chama `heal(min(10,E × H / 100))`. A cura ainda pode ser modificada ou vetada.
5. @910–955, para qualquer vítima com P > 0, sem bypass de encantamentos e com **dano original > 0,1**, o handler grava `max(0.1, danoAtual × (1 − P/10))`, onde 0,1 é o piso. Para quatro peças correspondentes de um mesmo peso, sem ajustes adicionais, P é 2, 4 ou 6. Os fatores são respectivamente 0,8, 0,6 e 0,4. A ordem dos demais listeners e a redução final em jogo exigem teste.

| Quatro correspondências | Condição e resultado solicitados antes dos bônus gerais |
|---|---|
| Fire | Com `IS_FIRE`, limpa fogo. Se o jogador tem foco Fire, aplica `SPELL_DAMAGE_EFFECT` 200 ticks, amplificador 1. |
| Water | Com `DROWN`, restaura ar ao máximo e soma 4 a P. |
| Earth | Se a altura dos olhos no mundo é < 20 e a comida < 4, define comida 20. |
| Air | Com `IS_FALL`, soma 4 a P. |
