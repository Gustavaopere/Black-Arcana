# Apotheosis 8.9.0 — divergência física e delta de afixos

**⚠️ Migração diferencial em aberto; cinco novos afixos certificados no escopo stock físico (ver fechamento ao final).** Inspeção read-only em 04/12/2026 do diretório Mods indicado por MODS_PATH.txt, com ZIP e javap JDK 21. A [modlist RPG Skill Tree](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/main/PROJECT-INSTRUCTIONS/modlist/modlist.md), blob 333c985699cd54cf0a7b622ff4d531f144507d73, ainda registra Apotheosis 8.8.0, AA 2.10.1, AE 1.6.2 e Placebo 9.9.2. Leitura física comprova divergência, não reconciliação editorial. NeoForge exato ativo, configs/datapacks e execução em jogo não verificados. Certificados históricos preservados, não transferidos à 8.9.0.

## Identidade física

| JAR | SHA-1 | SHA-256 |
|---|---|---|
| Apotheosis-1.21.1-8.9.0.jar | 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71 | 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e |
| ApothicAttributes-1.21.1-2.11.0.jar | 7ff0e452e10cb582c188626a413037e63db9ca04 | 17c42bb6dd5c0d820fe090e1bb5959578cd5ab7b70caf98a2a59b319fcc7e1ba |
| ApothicEnchanting-1.21.1-1.6.4.jar | d88e75b60e97dae8054ee10f3a92aa2bb812b8b9 | aff9837f45c1c981d47a9e60b780c37a151ef881937faf5f72092895104c8bbb |
| Placebo-1.21.1-9.9.4.jar | 007d52a42020a331d5272495f6d676e0ad1a2c13 | d8952c019d6e54befe37155bc9876985ec57bf73dd33872115c7a65ac6bceba0 |
| ApothicSpawners-1.21.1-1.4.0.jar | b3be29751daea738e691db8949cce079e5aae3be | f0cbc52ad606997789c36fac94ae651ab7e2e21c841e26a952c64041cad9cdbe |

## Delta comprovado

Normalização hífen/underscore somente nos caminhos históricos. 94/94 identidades stock 8.8.0 correspondem a recursos 8.9.0, zero removidos, cinco novos. Identidade não prova igualdade de conteúdo, bytecode ou dependências. Recorte combinado: 163 identidades históricas + 5 novas = 168; não universo integral. [Inventário histórico](INVADERS-8.8.0.md).

| ID novo | Ficha | SHA-256 do JSON |
|---|---|---|
| apotheosis:boots/ability/steadfast | [boots/ability/steadfast](affixes/boots/ability/steadfast.md) | b5a58394b73f4b276f0446ea6c65f2430c09489749edf22e57995dc7a22cc8d1 |
| apotheosis:boots/ability/surefooted | [boots/ability/surefooted](affixes/boots/ability/surefooted.md) | 68d6c06b152a9b0afbdabd5fbb4949de02769f18a77290375e5ce867bea51d14 |
| apotheosis:boots/ability/unhurried | [boots/ability/unhurried](affixes/boots/ability/unhurried.md) | 3e5e4088991e59527366844c8ea9c95b4af833111340ab12ce16e4b65e322473 |
| apotheosis:weapon/attribute/nullifying | [weapon/attribute/nullifying](affixes/weapon/attribute/nullifying.md) | c31da261427a3f352c15105d5e62a11799610fa276b0b5efd7eec2f85565e1ee |
| apotheosis:weapon/attribute/runebreaking | [weapon/attribute/runebreaking](affixes/weapon/attribute/runebreaking.md) | 1a48c64e2396f6faa43086dac2f56bcd93c7add93bf31c52232ac91e9a384bcc |

| Pasta de dados | JSONs físicos |
|---|---:|
| affixes | 99 |
| gems | 23 |
| apothic_elites | 4 |
| apothic_invaders | 31 |
| apothic_augments | 1 |
| rarities | 5 |
| gateways | 5 |
| gear_sets | 48 |
| rogue_spawners | 9 |
| tier_augments | 27 |
| affix_loot_entries | 96 |

Contagens de recursos não equivalem automaticamente a objetos independentes.

## Toggle: cadeia causal física

AttributeToggleAffix.canApplyTo(ItemStack,LootCategory,LootRarity):boolean (0–25) exige BOOTS e raridade presente no conjunto; isLevelIndependent(AffixInstance) retorna true. streamWornAffixes(Player) consulta somente EquipmentSlot.FEET, filtra AttributeToggleAffix; getWornAttributes une atributos em Set. handleToggle(ServerPlayer):void (0–83) retorna se conjunto vazio; se nenhum atributo estiver suprimido, passa true a withSuppressed; caso algum esteja suprimido, passa false, depois setToggles e sync. A operação é coletiva. prune(ServerPlayer) retém apenas atributos presentes nas botas e sincroniza se mudou. LivingEntityMixin consulta attachment de Player, testa isSuppressed, obtém AttributeInstance e substitui retorno por getCappedValue se existente.

AttributeToggles.getCappedValue(AttributeInstance):double (0–106) usa cache por atributo e contador de modificações; recalcula computeCap quando inválido ou contador mudou. Retorna min(inst.getValue(), cap). computeCap (0–204) calcula base + ADD_VALUE retidos, soma ADD_MULTIPLIED_BASE sobre subtotal, multiplica cada 1+ADD_MULTIPLIED_TOTAL retido e chama sanitizeValue. isRetained (0–10) aceita apenas SPRINTING_MODIFIER_ID. Não zera atributo nem apaga modificadores; não aumenta valores abaixo do cap. Pendente: rota de input/payload, registro/persistência do attachment, invalidação por equipamento/reload e consumidores finais de movimento/step height, inclusive leitores diretos relevantes fora da rota interceptada.

## Penetração de proteção: cadeia causal física

AttributeAffix.canApplyTo (0–52) rejeita LootCategory NONE, verifica categoria (ou conjunto vazio) e mapa de raridades. addModifiers (0–111) rejeita NONE, obtém ModifierInst da raridade, não publica se holder ausente, senão solicita StackAttributeModifiersEvent.addModifier com LootCategory.getSlots; retorno boolean descartado.

AA 2.11.0 LivingEntityMixin.apoth_applyProtPen(float,float,DamageSource,float):float delega em offset 7 a ALCombatRules.getDamageAfterProtection(LivingEntity,DamageSource,float,float):float. Lê source.getEntity(); somente LivingEntity fornece atributos vivos PROT_SHRED (s) e PROT_PIERCE (p). Para pontos P, P'=P*(1-s) se s>0.001; depois P''=P'-p se p>0.001. Se P''<=0 retorna D, senão D*getProtDamageReduction(P''). Default (39–50): 1-min(0.025*P'',0.85); se ALConfig.getProtExpr presente, avalia expressão com protPoints. CombatRulesMixin.getDamageAfterMagicAbsorb(float,float) tem caminho separado sem penetração. Não presumir que todo dano use esta rota. Não altera pontos armazenados. Pendentes: curva de magnitude, grupos/consumidores de equipamento, limites AA, anotação/rota host, bypass tags e configs físicas.

## Evidência reproduzível

| Membro de JAR | SHA-256 |
|---|---|
| dev/shadowsoffire/apotheosis/affix/effect/AttributeToggleAffix.class | 7e3891d491b0fed72fade36a5fcc1b99449c1c56a2642c3e0da6058e58aa509f |
| dev/shadowsoffire/apotheosis/attachments/AttributeToggles.class | 6e323ed784dd3f2507f337f5c0370352d68b648f037714be27450cd945e221ef |
| dev/shadowsoffire/apotheosis/mixin/LivingEntityMixin.class | aa8fc048c03bda8aef6c4613f223acff6c0a8767c24cce75d5f4b1026f9688ab |
| dev/shadowsoffire/apotheosis/affix/AttributeAffix.class | 73e2e2a28673fee188f1890d889a16a0151376eb531eeee2b985529e2ea49b7c |
| dev/shadowsoffire/apotheosis/affix/AttributeAffix$ModifierInst.class | 274c9b2f3db71e90a3c8c1f9d4f4f34847dc966950864c4256df4be1d3b2a65e |
| dev/shadowsoffire/apothic_attributes/api/ALCombatRules.class | e47331bdea31b733d001573a9da6505418d11f8035e51856f53508f673463fa4 |
| dev/shadowsoffire/apothic_attributes/mixin/LivingEntityMixin.class | 4edbdf0c2d9579e9e5116a35f349d46edee47485601de3a783d347cdd7e78292 |
| dev/shadowsoffire/apothic_attributes/mixin/CombatRulesMixin.class | da01741d691bbff7db96ef3e78af13d8c9768853336ef5fd6fa329b6d48abcd0 |

Reprodução: conferir hashes de JAR, listar ZIP via jar tf ou zipfile.ZipFile.namelist, calcular SHA-256 dos membros e executar javap -classpath JAR -p -c para as classes indicadas. Offsets relativos aos métodos compilados. Estado inicial das fichas novas: parciais (superado pelo fechamento abaixo); NO_MUTATION / fail-closed / NOT_VERIFIED / NOT_TESTED. Próximo: conciliar modlist e instalação, fechar cinco novos objetos e comparar diferencialmente as fichas antigas.

## Complemento físico — produtores e limites

ModifierInst.build(AffixInstance):AttributeModifier (0–27) usa makeUniqueId(), StepFunction.get(instance.level()) convertido float→double e operação armazenada. Placebo 9.9.4 StepFunction.get(float):float (0–28) retorna min + (int)(steps*(L+0.5F/steps))*step, aritmética float, sem clamp explícito nesse método. O cálculo dos steps e a faixa efetiva de L ainda devem ser confrontados com os produtores de níveis.

AA 2.11.0 ALObjects.Attributes.lambda$static$19 (0–18) declara prot_shred PercentageAttribute base 0, mínimo 0, máximo 0.9, syncable true. lambda$static$18 declara prot_pierce RangedAttribute base 0, mínimo 0, máximo 34, syncable true. São limites declarados no construtor, não garantia de imutabilidade pelo modpack. LivingEntityMixin.apoth_applyProtPen tem Redirect require=1, target CombatRules.getDamageAfterMagicAbsorb(FF)F dentro de LivingEntity.getDamageAfterMagicAbsorb(DamageSource,float):float. Isso prova a fronteira declarada do mixin; ainda falta confrontar bytecode host ativo e bypass. O WorldTier físico declara HAVEN, FRONTIER, ASCENT, SUMMIT, PINNACLE; confirma cinco identidades, não equivalência de comportamento.

| Membro adicional | SHA-256 |
|---|---|
| dev/shadowsoffire/placebo/util/StepFunction.class | 63f4461328c9b39ae1636e7b5a847150a3e8e0b716867f8401a1a25f76419bae |
| dev/shadowsoffire/apothic_attributes/api/ALObjects$Attributes.class | 9ae7ecd5454d1fb4e92619e39766b71aed37f4a39984f29e6ea36a2352ba03d8 |
| dev/shadowsoffire/apotheosis/tiers/WorldTier.class | bcca48e3122bad15162041fad5b4827c77e6f818aca7dd70577e29252801f876 |


## Fechamento causal dos cinco afixos — inspeção física 04/12/2026

Este complemento resolve as pendências de nível 2 explicitadas nas seções anteriores para as cinco fichas novas. Escopo: contratos stock dos JARs físicos, host NeoForge 21.1.250 (versão do último lançamento confirmada no log), sem alegação de execução dos mixins ou paridade de datapacks externos. Os 123 contratos históricos do provider continuam vinculados à 8.8.0; não foram promovidos.

### Ingresso, persistência e consumidores dos toggles

AdventureKeys.handleKeys(ClientTickEvent.Post) exige player não nulo, consumeClick, contexto/modificador ativo e screen nula (54–98); mapeamento stock Control + K (KEYSYM 75). Envia AttributeTogglesPayload vazio ao servidor. O payload apotheosis:attribute_toggles usa protocolo PLAY, versão 1, fluxo bidirecional. Provider.handle (0–54): clientbound aplica o Set recebido ao player local; serverbound só aceita contexto ServerPlayer e chama handleToggle, ignorando completamente o Set recebido. Não há cooldown/custo/roll explícito nessa cadeia. sync(ServerPlayer) envia somente ao jogador o estado atual. Não confundir estado enviado pelo cliente com autoridade do servidor.

Apoth.Attachments registra attribute_toggles com default EMPTY, serialize(AttributeToggles.CODEC,predicate não vazio) e copyOnDeath. CODEC serializa Set de holders de atributos por nome; STREAM_CODEC usa registry ATTRIBUTE. Cache de cap não serializado pelo codec de Set. withSuppressed adiciona ou remove o conjunto atual, retorna o mesmo objeto se inalterado, EMPTY se vazio. retain faz interseção com atributos autorizados pelas botas; AdventureEvents.equip(LivingEquipmentChangeEvent) chama prune no servidor quando FEET; syncAttributeToggles(EntityJoinLevelEvent) chama prune e sync para ServerPlayer. Não implica pruner a cada reload de datapack; troca de item/ingresso são os gatilhos demonstrados. AttributeInstanceMixin incrementa contador em setDirty HEAD. O cap retém apenas minecraft:sprinting e o valor base; LivingEntityMixin injeta em getAttributeValue HEAD, cancellable. Leitores diretos da instância não são interceptados por essa rota. Na base host, Player.getSpeed lê MOVEMENT_SPEED por getAttributeValue (1–8); aiStep também alimenta setSpeed (170–177). LivingEntity.maxUpStep lê STEP_HEIGHT pelo mesmo método (1–8), com piso 1 se passageiro controlador Player; Entity utiliza maxUpStep na resolução de colisão/candidatos de subida (127,186,242). Não é velocidade fixa nem altura de teleporte; somente limita o atributo consultado. Base Player MOVEMENT_SPEED 0.10000000149011612; leitura de dados salvos pode redefinir pelo walkingSpeed de Abilities. Bônus negativos abaixo do cap permanecem; bônus de outros mods/perks também podem ser limitados quando lidos pela rota interceptada.

### Seleção, magnitude, equipamento e proteção

AffixRegistry usa pasta dinâmica affixes e registra attribute/attribute_toggle. LootController.getAvailableAffixes filtra tipo, canApplyTo e Affix.isCompatibleWith(ItemAffixes). Este exige allMatch dos afixos vivos; isCompatibleWith(Affix) rejeita identidade igual ou exclusão em qualquer direção (0–54). Assim Steadfast exclui Surefooted/Unhurried simetricamente na seleção; os dois individuais não se excluem entre si pelos JSONs stock. Não é garantia de sanitização de stacks injetadas externamente.

LootRule.AffixLootRule solicita upgrade com GenContext.rand.nextFloat (133), grava ItemAffixes no item via AffixHelper.setAffixes (148); ItemAffixes.CODEC usa floatRange(0,2), Builder.upgrade ignora incremento <=0 e limita entrada a [0,2] antes do merge; AffixInstance.withNewLevel limita [0,2]. O construtor do record em si armazena float recebido. AffixHelper.getAffixesImpl rejeita stack vazia, raridade/holder não bound e canApplyTo falso; lê nível de ItemAffixes e produz AffixInstance (121–151), cache usa componentes AFFIXES e RARITY. Não supor que todo nível 2 seja rolagem inicial. StepFunction com min/max/step calcula N=Math.round((max-min)/step), exige N positivo e consistência de max em tolerância 1e-5; get(L) usa a fórmula anterior sem clamp próprio. Magnitudes stock abaixo são calculadas nominalmente, sujeitas à representação float.

AdventureEvents.affixModifiers recebe StackAttributeModifiersEvent, despacha sockets e AffixInstance.addModifiers para afixos válidos. Apoth.LootCategories registra BOW (bow/crossbow) com HAND; TRIDENT e MELEE_WEAPON com MAINHAND. AA ALObjects.EquipmentSlotGroups define HAND como MAINHAND+OFFHAND e MAINHAND somente mão principal. Affix.makeUniqueId usa namespace/path do afixo, grupo e sufixo (não UUID aleatório). AA StackAttributeModifiersBuilder.addModifier deduplica por holder do atributo e ID, retorna false se repetido; AttributeAffix ignora retorno. AA AttributeEvents.stackAttrModifierCompat cria evento a partir do ItemAttributeModifierEvent, posta em NeoForge.EVENT_BUS e, se houve alteração, reconstrói os modificadores compatíveis com grupos vanilla via EquipmentSlotCompat.toVanilla; grupo sem conversão é omitido. Afirmar solicitação/rota, não soma garantida em equipamentos concorrentes.

Host LivingEntity.getDamageAfterMagicAbsorb(DamageSource,float):float retorna imediatamente para BYPASSES_EFFECTS (0–11); resistência é anterior e condicionada a não BYPASSES_RESISTANCE (12–175), dano <=0 retorna 0 (175–182); BYPASSES_ENCHANTMENTS retorna dano sem etapa (183–194). Em ServerLevel obtém proteção e somente P>0 chama CombatRules.getDamageAfterMagicAbsorb(FF)F (237), callsite redirecionado pelo mixin AA. Sem P positivo não há penetração útil. Depois registra redução ENCHANTMENTS no DamageContainer; não representa dano final. AA lê atributos vivos do responsável da fonte, inclusive ataques indiretos quando o responsável é LivingEntity; não usa snapshot específico da arma. No arquivo físico config/apotheosis/apothic_attributes.cfg a Protection Formula é o default 1 - min(0.025 * protPoints, 0.85); não alegar configuração efetivamente carregada pelo jogo. Para exemplo D=10, P=20, s=.15 e p=5: residual 12, resultado 7; sem ambos, 5. Com residual <=0 retorna D.

### Proveniência complementar

| Artefato/membro | SHA-256 |
|---|---|
| dev/shadowsoffire/apotheosis/AdventureEvents.class | 84868ffac4ba49da394351b87680964750d5e6ef5c0c6aadc88552871b4711c8 |
| dev/shadowsoffire/apotheosis/Apoth$Attachments.class | 6161a5d23bbf9faaa2ce5966b29f1ce1dfd7f8459500903716df8bdccc995252 |
| dev/shadowsoffire/apotheosis/client/AdventureKeys.class | aae199c749201dbf737cd64da54137be95d03388ef74c54555bb22d9ad821bcf |
| dev/shadowsoffire/apotheosis/net/AttributeTogglesPayload.class | 39a68520578ddee471c9c6d7ec2cbcdb90d7a5ac4826dae39fe8e9e5ae2d0ed3 |
| dev/shadowsoffire/apotheosis/net/AttributeTogglesPayload$Provider.class | 8ffc5ea32f91e045b557f599fdae3d633786599916e2e3c5a9325ddddac107b8 |
| dev/shadowsoffire/apotheosis/mixin/AttributeInstanceMixin.class | 6bb2c08b5ed5193ec6b7d59202e8db709550e01d129a4b23c1a5f2e8e906d152 |
| dev/shadowsoffire/apotheosis/affix/AffixRegistry.class | a96b9176bf5e882e41c22abd247e471619d680ae17eee6ca9df49d17d87a9d16 |
| dev/shadowsoffire/apotheosis/affix/AffixHelper.class | 81f571c2b9abafa2ad0aff7c54f97633bdde076cb786b84dd270779b9fdfb270 |
| dev/shadowsoffire/apotheosis/affix/Affix.class | 565f7193d2a7bd7a6f683a54ca96ea94155a6241d72ccc37daa147b18fbac7fb |
| dev/shadowsoffire/apotheosis/affix/AffixInstance.class | e714a31e278877225d722ba4746e1d2bf441e0c64d6948b1c8c3a7a6bc22baf2 |
| dev/shadowsoffire/apotheosis/affix/ItemAffixes.class | 76e5aef4d9aa3ef2e05093bc1b11e206b18863899930922b21ed3ea58d80dcd0 |
| dev/shadowsoffire/apotheosis/affix/ItemAffixes$Builder.class | 8d1cbdd173ac6e324fd17e09751a908971f081dc717bd39ad41ec897e9afbe26 |
| dev/shadowsoffire/apotheosis/loot/LootController.class | d63c4df6d0548d2d6a6ce78f3a41e51b0351a2cd8bc80bfcb165d432a7968983 |
| dev/shadowsoffire/apotheosis/loot/LootRule$AffixLootRule.class | 818255d76fc589a4ed2c3294240ae79d13621f04293f6be84e4c154ce99670f2 |
| dev/shadowsoffire/apotheosis/Apoth$LootCategories.class | 17372d88e6fc8ec2f0faf42062f1e6eb49920aa78e75134c4b9adfc2fe666285 |
| dev/shadowsoffire/apothic_attributes/api/ALObjects$EquipmentSlotGroups.class | e6e194924fb97504eb1eba718981003fd2eea2e401761f0138e499fb391ed872 |
| dev/shadowsoffire/apothic_attributes/impl/AttributeEvents.class | 5ebb4273ed9297716790b82bc542cc6d9a97765168ad91110f75ad7801405738 |
| dev/shadowsoffire/apothic_attributes/modifiers/StackAttributeModifiersEvent.class | 6521c8118a590bcadfaca6e321413c1da5f7a04de5c5bfefac7493d992447bf3 |
| dev/shadowsoffire/apothic_attributes/modifiers/StackAttributeModifiersEvent$StackAttributeModifiersBuilder.class | 6d4e220df04d3491b13fde6fad371079929157d1060cf1333137cf933bb0e97c |
| net/minecraft/world/entity/LivingEntity.class | 52130dfb8dc4b5c48ec1ef12bf19b40ff29f6e38fc25b02b94202553f75ce5f4 |
| net/minecraft/world/entity/player/Player.class | 277a886c7267e82baa4378282e3c892f16338c0a6a779f1cf361a0af7d7b09fd |
| net/minecraft/world/entity/Entity.class | 4f65b7d5d4628e9f10a6a23e5a0f68814520d8019f4bc001924cd752c00eed84 |
| neoforge-21.1.250-client.jar | 01ba27020f208050884661ff393be3c392e02853d91825f9d5f1bb694282e83b |
| config/apotheosis/apothic_attributes.cfg | 336a1dcfde783fb49e7f5ae3f5905179e2e7800c0cd41cee8fc6bd210edb2e06 |

Reproduzir com os JARs e config acima, javap -p -c e javap -v -p para anotações Inject/Redirect dos mixins. Não copiar implementação. Estado das cinco fichas: SHA_EXACT_BINARY_BEHAVIOR / STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Limites: datapacks externos não reconciliados, conflitos com outros mixins e execução física não testados; não expandir a auditoria para toda infraestrutura sem lacuna causal específica.

## Continuidade — migração diferencial do lote de armadura

[Comparação 8.8.0 -> 8.9.0, 94 recursos históricos e 13 certificados migrados](EVIDENCE-8.8.0-8.9.0-AFFIX-DELTA.md). Os cinco novos certificados permanecem inalterados. Contagem de objetos não aumenta pela troca de versão; o texto histórico acima corresponde ao checkpoint anterior.
