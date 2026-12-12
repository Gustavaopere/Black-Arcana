# Affix Armor Attribute Mana

**Estado:** ✅ contrato técnico estático certificado — perfis e consumidor final pinados. NO_MUTATION; hook não verificado; QA físico não executado.

## Identidade

Apothic Compats 0.2.4.2 / Minecraft 1.21.1 / NeoForge. Fonte `ianm1647/apothic-compats@0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4`; SHA-1 da release `46d3699a4af63531fe84c69fdd2623fbe71fbc75`. Regular e ancient são IDs distintos de dados, agrupados nesta ficha sem pressupor equivalência ou ativação.

## `apothic_compats:armor/attribute/mana`

- [Fonte JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/armor/attribute/mana.json), blob `c5651a1677449b01b36e55d7912c9732b097f573`.
- Codec `apotheosis:attribute`; atributo `ars_nouveau:ars_nouveau.perk.max_mana`; operação `add_value`.
- Categorias: `["apotheosis:helmet","apotheosis:chestplate","apotheosis:leggings","apotheosis:boots","apotheosis:shield"]`; condições: `[{"type":"neoforge:mod_loaded","modid":"ars_nouveau"}]`.
- Definição: `{"affix_type":"stat","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Magnitude |
|---|---|
| apotheosis:common | 15–25; step 0.01 |
| apotheosis:uncommon | 30–40; step 0.01 |
| apotheosis:rare | 45–55; step 0.01 |
| apotheosis:epic | 60–70; step 0.01 |
| apotheosis:mythic | 75–85; step 0.01 |

## `apothic_compats:armor/attribute/ancient/mana`

- [Fonte JSON](https://github.com/ianm1647/apothic-compats/blob/0b9c900344dc536e4748e3ad0f3f18e03f2c3ba4/src/generated/resources/data/apothic_compats/affixes/armor/attribute/ancient/mana.json), blob `f0bb379ba8380c76de32499f17cf7d0da619f75d`.
- Codec `apotheosis:attribute`; atributo `ars_nouveau:ars_nouveau.perk.max_mana`; operação `add_value`.
- Categorias: `["apotheosis:helmet","apotheosis:chestplate","apotheosis:leggings","apotheosis:boots","apotheosis:shield"]`; condições: `[{"type":"neoforge:mod_loaded","modid":"ars_nouveau"},{"type":"neoforge:mod_loaded","modid":"ancientreforging"}]`.
- Definição: `{"affix_type":"stat","exclusive_set":[],"weights":{"quality":0.1,"weight":25}}`.

| Raridade | Magnitude |
|---|---|
| ancientreforging:ancient | 90–100; step 0.01 |

## Comportamento, targeting e limites

[AttributeAffix.java, Apotheosis 8.8.0](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/AttributeAffix.java), blob `c5740cb1f25040d9b941cc4a6a47d10318997dba`: canApplyTo exclui NONE, requer categoria elegível (ou conjunto vazio) e raridade presente. addModifiers retorna se categoria NONE ou atributo nulo; caso contrário emite modificador identificado pela instância, operação e valor em L para slots da categoria, via StackAttributeModifiersEvent. ADD_VALUE soma, ADD_MULTIPLIED_BASE incide sobre a base e ADD_MULTIPLIED_TOTAL sobre o total. StepFunction não constante: N=round((max−min)/step), magnitude=min+int(N×(L+0.5/N))×step; passo default 0,01. L é nível interno, não XP nem chance. Resultado final depende do atributo, clamps e consumidor downstream; não presumir equivalência a dano, resistência ou mana efetivos.

## Custos, estado e validação

Não é cast; sem mana, cooldown ou recurso consumível próprio. Equipamento e regras de raridade pertencem ao host; não há runtime, adapter ou hook implementado. Cadeia de consumo específica comprovada na seção seguinte. Ancient e mods opcionais são condicionais; carregamento e identidade binária não verificados.

## Cadeia final — Ars Nouveau 5.14.0

Fonte pinada [baileyholl/Ars-Nouveau@a4070672](https://github.com/baileyholl/Ars-Nouveau/tree/a4070672b58183e0a59dd86f3e20ad45dda07d24), revisão 5.14.0 declarada na modlist; reutiliza [sistema de mana](../✅-ars-nouveau/systems/player-mana.md). Paths abaixo relativos a src/main/java/com/hollingsworth/arsnouveau/.

- api/perk/PerkAttributes.java (2d2d240e3f026c705fee2b8f5b5e17b87e38a51c): MAX_MANA registrado com namespace ars_nouveau e path ars_nouveau.perk.max_mana, RangedAttribute base 0, min 0, max 10000, syncable; modifyEntityAttributes adiciona atributos ao EntityType.PLAYER. Não inferir suporte geral a mobs.
- api/util/ManaUtil.java (65571527a5da8504f1793226d68a8c4e2d3941fc), calcMaxMana(Player): sem capability retorna Mana(0,0); B=config.baseMax+glyphBonus×config.glyphmax+bookTier×config.tierMax. Defaults stock 100,15,50 (setup/config/ServerConfig.java, 9248ce223f89649bc33d034e9445bb4b5798d186). Se atributo existir, atualiza modificador transitório ars_nouveau:max_mana_mod ADD_VALUE quando B muda, obtém getValue e converte a int. O affix acrescenta magnitude como ADD_VALUE à fase aditiva antes de multiplicadores e clamp, não concede mana atual diretamente. Em seguida posta MaxManaCalcEvent; max/reserve podem ser alterados por listeners. api/event/MaxManaCalcEvent.java (14a20052e3ed591b7f409e4d0b12653320ceece9): setMax usa max(newMax,0); reserve inicial 0; setReserve chama Mth.clamp(0,newReserve,1) literalmente. Mana.getRealMax() = (int)(Max×(1.0−Reserve)). Não confundir atributo intermediário e capacidade utilizável, nem presumir valor efetivo sob config/listeners externos.
- common/event/ManaCapEvents.java (ef5751bc884cbca29a8037002853c4b95a584843), playerOnTick(PlayerTickEvent.Pre): somente ServerPlayer e gameTime % REGEN_INTERVAL == 0, capability presente. Regenera primeiro quando current != max ou forceSync (gameTime%60==0 dentro do gate); recalcula cap/reserve depois, atualiza se max mudou ou forceSync, envia sync. Login/respawn/troca de dimensão recalculam. Não tratar equipar/retirar afixo como recarga instantânea nem garantir reclamp imediato ao reduzir cap.
- common/capability/ManaCap.java (4073bb918896f00ed2ce763d28ce9df84692bea7): setMaxMana grava max sem ajustar current; setMana limita current a max ou zero; addMana/removeMana usam setMana; removeMana limita débito negativo a zero. syncToClient(ServerPlayer) envia PacketUpdateMana com NBT. common/capability/ManaData.java (94f9928e8d88fcdc26fef53c91c4746a488b03c5) serializa current double, max int, glyph int, book_tier int, reserved float. A autoridade continua em Ars; o produtor do modificador é Apotheosis, não um novo gerador de recurso.

**Contrato de integração:** ler composição do atributo, cap efetivo e current separadamente. Não duplicar modificador nativo ou escrever mana/cap por este catálogo. Custos de cast pertencem ao spell original. Ancient permanece condicionado a ancientreforging; configuração física, equivalência binária e QA não comprovadas. Evidência estática suficiente no recorte fonte pinada; STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
