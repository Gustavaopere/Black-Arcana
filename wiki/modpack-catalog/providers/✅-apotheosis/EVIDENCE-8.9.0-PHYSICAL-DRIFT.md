# Apotheosis 8.9.0 — divergência física e delta de afixos

**⚠️ Migração diferencial em aberto.** Inspeção read-only em 04/12/2026 do diretório Mods indicado por MODS_PATH.txt, com ZIP e javap JDK 21. A [modlist RPG Skill Tree](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/main/PROJECT-INSTRUCTIONS/modlist/modlist.md), blob 333c985699cd54cf0a7b622ff4d531f144507d73, ainda registra Apotheosis 8.8.0, AA 2.10.1, AE 1.6.2 e Placebo 9.9.2. Leitura física comprova divergência, não reconciliação editorial. NeoForge exato ativo, configs/datapacks e execução em jogo não verificados. Certificados históricos preservados, não transferidos à 8.9.0.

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

Reprodução: conferir hashes de JAR, listar ZIP via jar tf ou zipfile.ZipFile.namelist, calcular SHA-256 dos membros e executar javap -classpath JAR -p -c para as classes indicadas. Offsets relativos aos métodos compilados. Fichas novas parciais; NO_MUTATION / fail-closed / NOT_VERIFIED / NOT_TESTED. Próximo: conciliar modlist e instalação, fechar cinco novos objetos e comparar diferencialmente as fichas antigas.

## Complemento físico — produtores e limites

ModifierInst.build(AffixInstance):AttributeModifier (0–27) usa makeUniqueId(), StepFunction.get(instance.level()) convertido float→double e operação armazenada. Placebo 9.9.4 StepFunction.get(float):float (0–28) retorna min + (int)(steps*(L+0.5F/steps))*step, aritmética float, sem clamp explícito nesse método. O cálculo dos steps e a faixa efetiva de L ainda devem ser confrontados com os produtores de níveis.

AA 2.11.0 ALObjects.Attributes.lambda$static$19 (0–18) declara prot_shred PercentageAttribute base 0, mínimo 0, máximo 0.9, syncable true. lambda$static$18 declara prot_pierce RangedAttribute base 0, mínimo 0, máximo 34, syncable true. São limites declarados no construtor, não garantia de imutabilidade pelo modpack. LivingEntityMixin.apoth_applyProtPen tem Redirect require=1, target CombatRules.getDamageAfterMagicAbsorb(FF)F dentro de LivingEntity.getDamageAfterMagicAbsorb(DamageSource,float):float. Isso prova a fronteira declarada do mixin; ainda falta confrontar bytecode host ativo e bypass. O WorldTier físico declara HAVEN, FRONTIER, ASCENT, SUMMIT, PINNACLE; confirma cinco identidades, não equivalência de comportamento.

| Membro adicional | SHA-256 |
|---|---|
| dev/shadowsoffire/placebo/util/StepFunction.class | 63f4461328c9b39ae1636e7b5a847150a3e8e0b716867f8401a1a25f76419bae |
| dev/shadowsoffire/apothic_attributes/api/ALObjects$Attributes.class | 9ae7ecd5454d1fb4e92619e39766b71aed37f4a39984f29e6ea36a2352ba03d8 |
| dev/shadowsoffire/apotheosis/tiers/WorldTier.class | bcca48e3122bad15162041fad5b4827c77e6f818aca7dd70577e29252801f876 |
