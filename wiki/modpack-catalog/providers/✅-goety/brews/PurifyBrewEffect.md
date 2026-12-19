# Goety 3.2.3 — `purify_brew_effect`

Status: **🟡 EM CATALOGAÇÃO** — contrato técnico estático verificado via bytecode e decompilação; física não testada em jogo.

## Identidade e proveniência

- **Provider:** Goety (mod id `goety`).
- **JAR instalado e auditado:** `goety-3.2.3.jar` (NeoForge/Minecraft 1.21.1); SHA-256 `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`.
- **Identidade de efeito no artefato:** dois efeitos de brew registrados em `BrewEffects` via construtor `PurifyBrewEffect(String effectID, int soulCost, int cap, MobEffectCategory, int color, boolean removeDebuff)`:
  - `purify_debuff` — ingrediente `ModItems.WARTFUL_EGG` (categoria BENEFICIAL, cor 3692632, `removeDebuff=true`).
  - `purify_buff` — ingrediente `ModItems.WARPED_WARTFUL_EGG` (categoria HARMFUL, cor 3623498, `removeDebuff=false`).
- **Tipo:** BrewEffect (efeito de brew/preparação mágica).
- **Posição no inventário:** N/A — efeito de brew ativado por impacto de poção/brew ou consumo de bebida.
- **Aquisição documental:** Registrado em `BrewEffects.java` (linhas ~585–605): dois `this.register(new PurifyBrewEffect(...), <item>)` com IDs distintos.

## Ativação, causalidade e condições

- **Efeito instantâneo:** `isInstantenous()` retorna `true` (opcode `iconst_1`, `ireturn`).
- **Pode persistir (linger):** `canLinger()` retorna `true` (opcode `iconst_1`, `ireturn`).
- **Gatilho:** ativação de efeito de brew contra LivingEntity (`applyEntityEffect`).
- **Condições e filtros de alvo (`applyEntityEffect`):**\n  - Executa somente no servidor: `!pTarget.level().isClientSide`.\n  - Itera sobre todos os `Reference<MobEffect>` de `BuiltInRegistries.MOB_EFFECT.holders().toList()`.\n  - Flag por efeito:\n    - Se `removeDebuff == true`: `flag = !mobEffect.isBeneficial()` (remove efeitos não-benéficos).\n    - Se `removeDebuff == false`: `flag = mobEffect.isBeneficial()` (remove efeitos benéficos).\n  - Se `flag`, chama `pTarget.removeEffect(mobEffectHolder)`.\n  - Envia `SPurifyEffectPacket(pTarget.getId(), this.removeDebuff)` via `ModNetwork.sentToTrackingEntity(pTarget, ...)` para clientes rastreando o alvo.
- **Resultado se condição falhar:** nenhum efeito removido; pacote de partículas não enviado.

## Efeitos primários e secundários

- **Efeito principal:** remove todos os efeitos de status do alvo conforme a flag `removeDebuff`.\n  - `purify_debuff` (removeDebuff=true): remove todos os efeitos não-benéficos (debuffs) do alvo.\n  - `purify_buff` (removeDebuff=false): remove todos os efeitos benéficos (buffs) do alvo.\n  - Iteração sobre o registry completo de `MOB_EFFECT` (vanilla + mods registrados).
- **Efeitos secundários:** envia pacote `SPurifyEffectPacket` para clientes rastreando o alvo (efeito visual/partícula de purificação no cliente).
- **Separar solicitação de efeito de efeito realmente aplicado:** solicitação = impacto/consumo do brew; efeito aplicado = remoção de efeitos de status conforme flag, executada apenas no servidor.

## Parâmetros e fórmulas exatos

- **IDs dos efeitos:** `purify_debuff` e `purify_buff` (prefixo de registro `effect.goety.purify_debuff` / `effect.goety.purify_buff`).
- **Custo de alma (soul cost):**\n  - `purify_debuff`: `BrewConfig.PurifyDebuffsCost.get()` — padrão **50** (range [1, Integer.MAX_VALUE]).\n  - `purify_buff`: `BrewConfig.PurifyBuffsCost.get()` — padrão **50** (range [1, Integer.MAX_VALUE]).
- **Capacidade extra:** `BrewConfig.PurifyDebuffsCapacity.get()` / `BrewConfig.PurifyBuffsCapacity.get()` (valores de config; defaults não extraídos neste recorte — NÃO VERIFICADO).
- **Categorias:** `purify_debuff` = `MobEffectCategory.BENEFICIAL`; `purify_buff` = `MobEffectCategory.HARMFUL`.
- **Cores:** `purify_debuff` = `3692632`; `purify_buff` = `3623498`.
- **Duração:** não aplicável (efeito instantâneo).
- **Alcance:** toque/consumo (bebida).
- **Tipo de alvo:** LivingEntity.
- **Dano/tipo de dano:** N/A — não causa dano direto.
- **Cooldown:** N/A — não definido.
- **Cargas:** N/A.
- **Limites e unidades:** nenhuma dependência de `pAmplifier` observada no corpo do método; a remoção é total sobre o conjunto filtrado.

## Grafo técnico e consumidores

- **Classe:** `com.Polarice3.Goety.common.effects.brew.PurifyBrewEffect`
- **Superclasse:** `com.Polarice3.Goety.common.effects.brew.BrewEffect`
- **Campo público:** `public boolean removeDebuff` — controla a direção da purificação (true = remove debuffs; false = remove buffs).
- **Construtor:** `PurifyBrewEffect(String effectID, int soulCost, int cap, MobEffectCategory mobEffectCategory, int color, boolean removeDebuff)` chama `super(effectID, soulCost, cap, mobEffectCategory, color)` e armazena `this.removeDebuff = removeDebuff`.
- **Método principal:** `applyEntityEffect(LivingEntity pTarget, @Nullable Entity pSource, @Nullable Entity pIndirectSource, int pAmplifier)`:\n  - Verifica `!pTarget.level().isClientSide`.\n  - Loop sobre `BuiltInRegistries.MOB_EFFECT.holders().toList()`.\n  - Seleciona efeitos conforme `removeDebuff` e `isBeneficial()`.\n  - `pTarget.removeEffect(mobEffectHolder)`.\n  - `ModNetwork.sentToTrackingEntity(pTarget, new SPurifyEffectPacket(pTarget.getId(), this.removeDebuff))`.
- **Registries/Recursos:** `BrewEffects` registry; `BrewConfig.PurifyDebuffsCost`, `BrewConfig.PurifyBuffsCost`; `BuiltInRegistries.MOB_EFFECT`; `ModNetwork`/`SPurifyEffectPacket`; ingredientes `ModItems.WARTFUL_EGG` (purify_debuff) e `ModItems.WARPED_WARTFUL_EGG` (purify_buff).
- **Callsites relevantes:** consumo de brew → `BrewEffectInstance` aplica efeito → `PurifyBrewEffect.applyEntityEffect` → remoção em massa de efeitos de status + pacote de rede.
- **Offsets/instruções JVM** (do bytecode do JAR instalado):\n  - Construtor: `aload_0`, `ldc <effectID>`, `iload_2` (soulCost), `iload_3` (cap), `getstatic <categoria>`, `ldc <cor>`, `invokespecial BrewEffect(...)`, `putfield removeDebuff`, `return`.\n  - `applyEntityEffect`: `isClientSide` check, `getstatic BuiltInRegistries.MOB_EFFECT`, `holders()`, `toList()`, `iterator()`, `isBeneficial()`, `removeEffect`, `sentToTrackingEntity`, `new SPurifyEffectPacket`.

## Autoria, estado e persistência

- **Author/Proprietário:** Polarice3 (autor do mod Goety).
- **Owner/Caster:** Não aplica (efeito é auto-aplicado ao consumir brew).
- **Target:** LivingEntity alvo (servidor).
- **Atribuição de dano/NBT:** nenhum dano; remove instâncias de MobEffectInstance do mapa de efeitos do alvo.
- **Sincronização de rede:** remoção de efeitos é sincronizada automaticamente; adicionalmente `SPurifyEffectPacket` é enviado aos clientes rastreando o alvo para o efeito visual.
- **Reload/descartar:** remoção imediata e permanente dos efeitos; sem persistência do brew após aplicação.

## Interoperabilidade e design de perks

- **Parâmetros que perks poderiam alterar:** custos de alma (50/50), flag `removeDebuff` (direção da purificação), conjunto filtrado (isBeneficial), pacote visual.
- **Authority do provider:** Goety é a autoridade sobre o critério `isBeneficial()` do registry global — efeitos de terceiros com categoria incomum podem escapar de ambas as direções (ex.: NEUTRAL é removido apenas por purify_debuff, pois `!isBeneficial()` inclui NEUTRAL e HARMFUL).
- **Riscos causalmente observáveis:** efeitos NEUTRAL de mods são removidos pelo `purify_debuff` (flag `!isBeneficial()`); perks que dependam de efeitos NEUTRAL podem ser dissolvidos inesperadamente; ponto observável sem homologação de API.
- **Como localizar o ponto no código:** classe `PurifyBrewEffect` no pacote `com.Polarice3.Goety.common.effects.brew`; método `applyEntityEffect` é o entry point observável.

## Validação e pendências

- **Evidências reproduzíveis:**\n  - `Get-FileHash -Algorithm SHA256 \"goety-3.2.3.jar\"` → `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`\n  - `jar tf goety-3.2.3.jar` — confirma presença de `PurifyBrewEffect.class`\n  - `javap -classpath goety-3.2.3.jar -p -s -c com.Polarice3.Goety.common.effects.brew.PurifyBrewEffect` — confere assinaturas e offsets (confirmado: construtor `(Ljava/lang/String;IILnet/minecraft/world/effect/MobEffectCategory;IZ)V`, campo `removeDebuff`, isInstantenous `()Z`, canLinger `()Z`, applyEntityEffect `(Lnet/minecraft/world/entity/LivingEntity;Lnet/minecraft/world/entity/Entity;Lnet/minecraft/world/entity/Entity;I)V`)\n  - Fonte: `scratch/goety-decomp/com/Polarice3/Goety/common/effects/brew/PurifyBrewEffect.java`\n  - Registro: `BrewEffects.java` (dois registros: purify_debuff com WARTFUL_EGG; purify_buff com WARPED_WARTFUL_EGG).\n- **Testes existentes:** nenhum teste físico (cliente/servidor) executado nesta etapa.\n- **Limites do contrato:** defaults de `PurifyDebuffsCapacity`/`PurifyBuffsCapacity` não extraídos neste recorte; comportamento do pacote `SPurifyEffectPacket` no cliente não verificado.\n- **Próximos testes necessários:** validação física (aplicar purify_debuff com debuffs ativos; aplicar purify_buff com buffs ativos); verificação de efeitos NEUTRAL de mods; teste do pacote visual.