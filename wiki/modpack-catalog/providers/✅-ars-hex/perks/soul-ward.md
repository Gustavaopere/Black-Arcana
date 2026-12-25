# Soul Ward — Ars Hex Unity 5.0.4b

✅ **Thread `ars_hex:thread_soul_ward`** · `ars_hex` · `ars_hex-1.21.1-5.0.4b.jar` · SHA-1 `2354710ea312e2a6e0fbc3eb2dbafb8e06f10cf4` · Minecraft 1.21.1, NeoForge 21.1.250, Java 21.

Descrição técnica própria. [Manifesto de classes e dados](../EXACT-5.0.4b-N2-EVIDENCE.json) · [Reprodução e dependências](../README.md) · [Registros](../REGISTRIES.md). Classe de referência `com/alexthw/ars_hex/malum/perks/SoulWardPerk.class`, SHA-256 `8bae30b967c89da75fef928eed854d3874250e8b556b31abf632311f52b33c5e`. Offsets decimais de `javap -p -c` antes das transformações do modpack.

## Ativação e estado

`ArsNouveauRegistry.registerCompatPerks` @0–8 exige `malum` e @11–14 registra o singleton no `PerkRegistry`. A [receita](../ACQUISITION.md) `data/ars_hex/recipe/thread_soul_ward.json` no Enchanting Apparatus usa uma Blank Thread, pedestais próprios, 0 Source e `keepNbtOfReagent=false`. A receita depende de Malum e da seleção efetiva de datapacks.

`AlterationTile` verifica compatibilidade do slot e armazena as perks na armadura. `IPerkHolder.getPerkInstances` @10–101 combina pelos índices comuns a lista do tier e as perks gravadas. `AnimatedMagicArmor.getDefaultAttributeModifiers` @7–74 chama `SoulWardPerk.applyAttributeModifiers(ItemAttributeModifiers, ItemStack, int, EquipmentSlotGroup)` com `s=PerkSlot.value` e o grupo da peça. O valor depende da grade, não de XP ou de quantas vezes o alvo foi atingido.

O retorno é uma lista de modificadores para o portador. O identificador vem de `INSTANCE.getRegistryName()`. Não há sufixo por slot nesta classe. Duplicatas do mesmo par atributo/ID podem substituir uma contribuição anterior. A pilha guarda a seleção em `ARMOR_PERKS`. Reavaliar ao trocar, retirar ou carregar a peça. O efeito da thread não exige mana, cast, alvo espacial, período próprio, AOE ou projétil.


## Capacidade, integridade e consumo

`SoulWardPerk` @1–26 soma `2 × s` com `ADD_VALUE` a `SOUL_WARD_CAPACITY`. @29–56 acrescenta `0,5 × s` com `ADD_MULTIPLIED_BASE` a `SOUL_WARD_INTEGRITY`. Para slots 1/2/3, os pares são (+2, +0,5), (+4, +1) e (+6, +1,5). `MalumAttributes.<clinit>` @143–241 registra integridade com base 1 e capacidade com base 0, ambas sincronizáveis e limitadas a [0, 2048]. A carga atual pertence ao attachment de Malum, separado do modificador.

1. `SoulWardHandler.shieldPlayer(LivingDamageEvent$Pre)` @1–64 exige servidor, dano corrente positivo e ausência de `BYPASSES_SOUL_WARD`. Solicita cooldown ×4 inclusive se a Ward está vazia. Só absorve com saldo positivo.
2. @68–206 constrói os valores de `ModifySoulWardPropertiesEvent` e consulta os resultados depois dos respondentes e do barramento. Os padrões de `CommonConfig.lambda$static$6/$7` são multiplicadores de dano recebido próximos de 0,70 físico e 0,10 mágico, faixa [0, 1]. As frações iniciais **absorvidas** são seus complementos. A integridade usada começa em `2 × atributo`. A [tag mágica](../systems/damage-tags.md) seleciona a fração.
3. @208–271 pede `A = danoCorrente × fração` e desconta `A / max(integridadeDoEvento, 0,01)`. `SoulWardData.setSoulWard` aplica piso zero e marca o estado para sincronização. Publica `SoulWardDamageEvent`. @344–352 grava `danoCorrente − A`. Esse método não limita A ao saldo que restava. Por exemplo, 10 de dano de magia, integridade do atributo 2 e defaults sem outros eventos pedem aproximadamente 9 absorvidos e 2,25 de consumo.

## Recuperação e integração

`SoulWardHandler.entityTick` @1–65 processa no servidor entidades vivas com capacidade diferente de zero ou attachment anterior. `SoulWardData.tickData` @1–108 reduz o contador abaixo do máximo, ajusta a espera e, quando vencida, chama `recoverSoulWard` com 1, escalado por `SOUL_WARD_RECOVERY_GAIN` (base 1). O ciclo normal usa `floor(soulWardRate / SOUL_WARD_RECOVERY_RATE)`, padrão 100 ticks com taxa 1. `addCooldown` mantém a maior espera e `tryCorrectCooldown` pode reduzi-la se a taxa mudar. A capacidade limita o saldo no tick, inclusive após desequipar. `MalumAttachmentTypes` usa `CODEC` e `STREAM_CODEC` de `SoulWardData` para saldo, espera e multiplicador, com `syncData` no estado sujo.

**Teste pendente.** Medir saldo quase esgotado, magia, bypass, remoção, relog e listeners que alteram propriedades. Estes eventos são pontos observáveis para uma perk futura. Manter a absorção no Malum e a autoridade de Backlash no Black Arcana.

[Fluxo compilado das três threads](../EXACT-BINARY-PERK-SCYTHE-DATAFLOW-5.0.4b.md) · [Matriz causal](../PERK-CAUSAL-ENGINEERING-MATRIX-5.0.4b.md).

**Escopo** — `STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED`. Black Arcana preserva um único processamento no servidor. RPG Skill Tree e Enshrouded não devem atribuir progressão, custo ou perigo a um callback sem confirmar sua origem e resultado. Manter a integração desativada se faltar o contrato.
