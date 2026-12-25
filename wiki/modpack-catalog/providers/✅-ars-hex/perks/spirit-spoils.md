# Spirit Spoils — Ars Hex Unity 5.0.4b

✅ **Thread `ars_hex:thread_soul_spoils`** · `ars_hex` · `ars_hex-1.21.1-5.0.4b.jar` · SHA-1 `2354710ea312e2a6e0fbc3eb2dbafb8e06f10cf4` · Minecraft 1.21.1, NeoForge 21.1.250, Java 21.

Descrição técnica própria. [Manifesto de classes e dados](../EXACT-5.0.4b-N2-EVIDENCE.json) · [Reprodução e dependências](../README.md) · [Registros](../REGISTRIES.md). Classe de referência `com/alexthw/ars_hex/malum/perks/SpiritSpoilsPerk.class`, SHA-256 `038a67c092faae1b3d4f377d2aea6f3a54329c4335058e2f420de6701c18e36d`. Offsets decimais de `javap -p -c` antes das transformações do modpack.

## Ativação e estado

`ArsNouveauRegistry.registerCompatPerks` @0–8 exige `malum` e @25–28 registra o singleton no `PerkRegistry`. A [receita](../ACQUISITION.md) `data/ars_hex/recipe/thread_soul_spoils.json` no Enchanting Apparatus usa uma Blank Thread, pedestais próprios, 0 Source e `keepNbtOfReagent=false`. A receita depende de Malum e da seleção efetiva de datapacks.

`AlterationTile` verifica compatibilidade do slot e armazena as perks na armadura. `IPerkHolder.getPerkInstances` @10–101 combina pelos índices comuns a lista do tier e as perks gravadas. `AnimatedMagicArmor.getDefaultAttributeModifiers` @7–74 chama `SpiritSpoilsPerk.applyAttributeModifiers(ItemAttributeModifiers, ItemStack, int, EquipmentSlotGroup)` com `s=PerkSlot.value` e o grupo da peça. O valor depende da grade, não de XP ou de quantas vezes o alvo foi atingido.

O retorno é uma lista de modificadores para o portador. O identificador vem de `INSTANCE.getRegistryName()`. Não há sufixo por slot nesta classe. Duplicatas do mesmo par atributo/ID podem substituir uma contribuição anterior. A pilha guarda a seleção em `ARMOR_PERKS`. Reavaliar ao trocar, retirar ou carregar a peça. O efeito da thread não exige mana, cast, alvo espacial, período próprio, AOE ou projétil.


## Exposição e morte

`SpiritSpoilsPerk` @1–24 adiciona `s` por `ADD_VALUE` a `MalumAttributes.SPIRIT_SPOILS`. O atributo sincronizável `malum:spirit_spoils` começa em zero e vai até 2048 (@59–79). Slots 1/2/3 fornecem +1/+2/+3. A thread por si só não expõe almas.

- `SoulDataHandler.exposeSoul(LivingDamageEvent$Post)` @1–132 exige dano original positivo. `#malum:can_soul_shatter` inclui `malum:voodoo` de [Soul Shatter](../glyphs/soul-shatter.md). Também pode haver exposição pelo attachment da entidade direta ou por arma em `#malum:soul_shatter_capable_weapon`, que inclui `#malum:scythe`, ou por Soul Strike. `getSoulHunterWeapon` seleciona a pilha do bumerangue quando ele é a fonte direta e a mão principal nos demais casos.
- `LivingSoulData.setExposed` grava 200 ticks. `tickDuration` reduz um por tick enquanto `shouldDropSpirits` encontra duração positiva e ausência de `soulless`. A janela pertence à vítima. `SoulHarvestHandler.onDeath` @1–157 exclui evento cancelado, vítima jogador, alma já ausente e criatura de spawner quando `lameSpawners` está ativo (padrão falso). Dentro da janela pede a colheita, registra o tempo no coletor se houver e marca a vítima como sem alma.
- O coletor preferido vem de `DamageSource.getEntity()` quando `LivingEntity` e, nos demais casos, de `getLastHurtByMob`. Pode diferir de quem abriu a janela. `SpiritSpawner.getSpiritDrops` @1–83 prioriza itens personalizados. Sem entidade elegível ou dados de espíritos retorna lista vazia. Sem coletor usa os itens base.

## Fórmula e resultado

`SoulHarvestHandler.applySpiritLootBonuses` @0–135 usa uma lista não vazia de pilhas, calcula `floor(atributo do coletor)` e permite mudanças via `ModifySpiritSpoilsEvent`. Para cada unidade do bônus final positivo, sorteia `nextInt(tamanho da lista)` e aumenta uma pilha em uma unidade, com reposição. O bônus é total por avaliação, sem aumento automático em cada tipo. `SpiritSpawner.spawnSpirits` @1–97 tenta inserir uma entidade por unidade de pilha não vazia. `dropSpirits` @15–78 também pode armazenar `CACHED_SPIRIT_DROPS` e o UUID do coletor quando há ingrediente de dados. Consulta de cache e inserção são operações distintas e o retorno de inserção não confirma coleta.

**Interoperabilidade e teste pendente.** Comparar morte imediata e após a janela, coletor diferente, dois tipos de espírito e modificador negativo do evento. Para Mastery correlacionar vítima, morte e resultado efetivo. Não criar uma recompensa por consulta de lista, efeito, cache ou entidade visual.

[Fluxo compilado das três threads](../EXACT-BINARY-PERK-SCYTHE-DATAFLOW-5.0.4b.md) · [Matriz causal](../PERK-CAUSAL-ENGINEERING-MATRIX-5.0.4b.md).

**Escopo** — `STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED`. Black Arcana preserva um único processamento no servidor. RPG Skill Tree e Enshrouded não devem atribuir progressão, custo ou perigo a um callback sem confirmar sua origem e resultado. Manter a integração desativada se faltar o contrato.
