# Goety 3.2.3 — `strip_brew_effect`

Status: **🟡 EM CATALOGAÇÃO** — contrato técnico estático verificado via bytecode e decompilação; física não testada em jogo.

## Identidade e proveniência

- **Provider:** Goety (mod id `goety`).
- **JAR instalado e auditado:** `goety-3.2.3.jar` (NeoForge/Minecraft 1.21.1); SHA-256 `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`.
- **Identidade de efeito no artefato:** `strip` — efeito de brew registrado em `BrewEffects` via construtor `StripBrewEffect(int soulCost, int capacityExtra)` com ingrediente `Items.MANGROVE_ROOTS`.
- **Tipo:** BrewEffect (efeito de brew/preparação mágica).
- **Posição no inventário:** N/A — efeito de brew ativado por impacto de poção/brew ou consumo de bebida.
- **Aquisição documental:** Registrado em `BrewEffects.java` (linha ~589): `this.register(new StripBrewEffect((Integer)BrewConfig.StripArmorCost.get(), (Integer)BrewConfig.StripArmorCapacity.get()), Items.MANGROVE_ROOTS);`.

## Ativação, causalidade e condições

- **Efeito instantâneo:** `isInstantenous()` retorna `true` (opcode `iconst_1`, `ireturn`).
- **Pode persistir (linger):** `canLinger()` retorna `true` (opcode `iconst_1`, `ireturn`).
- **Gatilho:** ativação de efeito de brew contra LivingEntity (`applyEntityEffect`).
- **Condições e filtros de alvo (`applyEntityEffect`):**\n  - Slots de armadura fixos: `[FEET, LEGS, CHEST, HEAD]` (array de 4).\n  - Loop de `pAmplifier + 1` iterações; cada iteração sorteia um slot aleatório entre os 4.\n  - Se alvo é `Mob` e chance de drop do equipamento <= 0, armadura é EMPTY (não dropa).\n  - Se armadura tem encantamento `BINDING_CURSE` level > 0, armadura é EMPTY (não dropa).\n  - Cria ItemEntity na posição do alvo com pickup delay 80.\n  - Se adição ao mundo bem-sucedida (ou item tem entidade custom), remove slot de armadura do alvo e toca som de equipamento genérico.\n- **Resultado se condição falhar:** armadura não removida; ItemEntity não spawnado.

## Efeitos primários e secundários

- **Efeito principal:** remove armadura do alvo, sorteando slots.\n  - Slots: FEET, LEGS, CHEST, HEAD (4 possíveis).\n  - Loop: `for (int i = 0; i < pAmplifier + 1; i++)` — até `amplifier + 1` tentativas.\n  - Cada tentativa sorteia `armorSlots[pTarget.getRandom().nextInt(4)]`.\n  - Armadura é dropada como ItemEntity na posição do alvo com delay de pickup 80 ticks.\n- **Efeitos secundários:** toca som `SoundEvents.ARMOR_EQUIP_GENERIC` (10.0F volume, 1.5F pitch) para todos (`SPlayWorldSoundPacket`) e no alvo; sem efeito de status adicional.\n- **Separar solicitação de efeito de efeito realmente aplicado:** solicitação = impacto/consumo do brew; efeito aplicado = remoção de slots de armadura sorteados e drop como ItemEntity.

## Parâmetros e fórmulas exatos

- **ID do efeito:** `strip` (prefixo de registro `effect.goety.strip`).
- **Custo de alma (soul cost):** configurado via `BrewConfig.StripArmorCost.get()` — valor padrão **25** (range [1, Integer.MAX_VALUE]).
- **Capacidade extra:** configurado via `BrewConfig.StripArmorCapacity.get()` — valor padrão **1** (range [0, Integer.MAX_VALUE]).
- **Categoria:** `MobEffectCategory.HARMFUL` (prejudicial).
- **Cor do efeito:** `5329233` (0x3275FF) — cor RGB aplicada ao ícone/partículas.
- **Duração:** não especificada no bytecode observado; efeitos brew padrão usam duração definida pela bebida/registro.
- **Alcance:** toque/consumo (bebida).
- **Tipo de alvo:** LivingEntity com armadura (Mob ou não).
- **Dano/tipo de dano:** N/A — não causa dano direto; apenas remoção de armadura.
- **Cooldown:** N/A — não definido.
- **Cargas:** N/A.
- **Limites e unidades:** `pAmplifier` (0-255) controla número de tentativas (`amplifier + 1`); slots sorteados entre 4 possíveis; pickup delay 80 ticks; Binding Curse bloqueia drop.

## Grafo técnico e consumidores

- **Classe:** `com.Polarice3.Goety.common.effects.brew.StripBrewEffect`
- **Superclasse:** `com.Polarice3.Goety.common.effects.brew.BrewEffect`
- **Construtor:** `StripBrewEffect(int soulCost, int capacityExtra)` chama `super("strip", soulCost, capacityExtra, MobEffectCategory.HARMFUL, 5329233)`.
- **Método principal:** `applyEntityEffect(LivingEntity pTarget, @Nullable Entity pSource, @Nullable Entity pIndirectSource, int pAmplifier)`:\n  - Define `EquipmentSlot[] armorSlots = {FEET, LEGS, CHEST, HEAD}`.\n  - Loop `i < pAmplifier + 1`:\n    - Sorteia slot: `armorSlots[pTarget.getRandom().nextInt(armorSlots.length)]`.\n    - Obtém ItemStack da armadura do slot.\n    - Se alvo é Mob e drop chance <= 0, armadura = EMPTY.\n    - Se Binding Curse > 0, armadura = EMPTY.\n    - Se não vazia: cria ItemEntity, setPickUpDelay(80), adiciona ao mundo, remove slot com EMPTY, toca som.
- **Registries/Recursos:** `BrewEffects` registry; `BrewConfig.StripArmorCost`, `BrewConfig.StripArmorCapacity`; `Items.MANGROVE_ROOTS` como ingrediente catalisador; `Enchantments.BINDING_CURSE` consultado via registryAccess lookup.
- **Callsites relevantes:** consumo de brew → `StripBrewEffectInstance` aplica efeito → `StripBrewEffect.applyEntityEffect` → remoção de armadura.
- **Offsets/instruções JVM** (do bytecode do JAR instalado):\n  - Construtor: `aload_0`, `ldc \"strip\"`, `iload_1`, `iload_2`, `getstatic MobEffectCategory.HARMFUL`, `ldc 5329233`, `invokespecial BrewEffect(...)`, `return`.\n  - `applyEntityEffect`: `getstatic EquipmentSlot[FEET...]` array, loop `i < pAmplifier+1`, `nextInt(4)`, `getItemBySlot`, `getEquipmentDropChance`, `getItemEnchantmentLevel BINDING_CURSE`, `new ItemEntity`, `setPickUpDelay(80)`, `addFreshEntity`, `setItemSlot EMPTY`, `SPlayWorldSoundPacket`.

## Autoria, estado e persistência

- **Author/Proprietário:** Polarice3 (autor do mod Goety).
- **Owner/Caster:** Não aplica (efeito é auto-aplicado ao consumir brew).
- **Target:** LivingEntity com armadura.
- **Atribuição de dano/NBT:** nenhum dano; armadura removida e dropada como ItemEntity (pickup delay 80 ticks).
- **Sincronização de rede:** envio do pacote de som para todos; remoção de armadura sincronizada automaticamente.
- **Reload/descartar:** remoção imediata; ItemEntity persiste no mundo com delay de pickup.

## Interoperabilidade e design de perks

- **Parâmetros que perks poderiam alterar:** custo de alma (25), capacidade extra (1), número de tentativas (amplifier + 1), slots sorteados, pickup delay.
- **Authority do provider:** Goety é a autoridade sobre quais slots são sorteados e como a armadura é removida/dropada.
- **Riscos causalmente observáveis:** perks que alteram inventário de armadura ou encantamentos (Binding Curse) podem entrar em conflito; ponto observável sem homologação de API.
- **Como localizar o ponto no código:** classe `StripBrewEffect` no pacote `com.Polarice3.Goety.common.effects.brew`; método `applyEntityEffect` é o entry point observável.

## Validação e pendências

- **Evidências reproduzíveis:**\n  - `Get-FileHash -Algorithm SHA256 \"goety-3.2.3.jar\"` → `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`\n  - `jar tf goety-3.2.3.jar` — confirma presença de `StripBrewEffect.class`\n  - `javap -classpath goety-3.2.3.jar -p -s -c com.Polarice3.Goety.common.effects.brew.StripBrewEffect` — confere assinaturas e offsets (confirmado: construtor `(II)V`, isInstantenous `()Z`, canLinger `()Z`, applyEntityEffect `(Lnet/minecraft/world/entity/LivingEntity;Lnet/minecraft/world/entity/Entity;Lnet/minecraft/world/entity/Entity;I)V`)\n  - Fonte: `scratch/goety-decomp/com/Polarice3/Goety/common/effects/brew/StripBrewEffect.java`\n- **Testes existentes:** nenhum teste físico (cliente/servidor) executado nesta etapa.\n- **Limites do contrato:** comportamento com encantamentos e Mob com drop chance não testado; interação com perks que alteram Binding Curse não testada.\n- **Próximos testes necessários:** validação física em ambiente modpack (consumir brew strip, verificar remoção de armadura e drop como ItemEntity); teste com diferentes amplificadores e slots.