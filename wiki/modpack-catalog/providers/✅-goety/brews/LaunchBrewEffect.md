# Goety 3.2.3 — `launch_brew_effect`

Status: **🟡 EM CATALOGAÇÃO** — contrato técnico estático verificado via bytecode e decompilação; física não testada em jogo.

## Identidade e proveniência

- **Provider:** Goety (mod id `goety`).
- **JAR instalado e auditado:** `goety-3.2.3.jar` (NeoForge/Minecraft 1.21.1); SHA-256 `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`.
- **Identidade de efeito no artefato:** `launch` — efeito de brew registrado em `BrewEffects` via construtor `LaunchBrewEffect()` com ingrediente `Items.FIREWORK_ROCKET`.
- **Tipo:** BrewEffect (efeito de brew/preparação mágica).
- **Posição no inventário:** N/A — efeito de brew ativado por consumo da bebida.
- **Aquisição documental:** Registrado em `BrewEffects.java` (linha ~578): `this.register(new LaunchBrewEffect(), Items.FIREWORK_ROCKET);`.

## Ativação, causalidade e condições

- **Efeito instantâneo:** `isInstantenous()` retorna `true` (opcode `iconst_1`, `ireturn`).
- **Pode persistir (linger):** `canLinger()` retorna `true` (opcode `iconst_1`, `ireturn`).
- **Gatilho:** ativação de efeito de brew contra LivingEntity (`applyEntityEffect`).
- **Condições e filtros de alvo (`applyEntityEffect`):**\n  - Executa somente no servidor para o envio da rede; toca som no alvo.\n  - Verifica se `pIndirectSource` é `LivingEntity` e usa `CuriosFinder.hasWindyRobes(livingEntity)`; se verdadeiro, define `extra = 1`.\n  - Chama `MobUtil.push(pTarget, 0.0, 1.0F + extra + pAmplifier, 0.0)`.
- **Resultado se condição falhar:** sem rolé rio; o efeito sempre empurra o alvo verticalmente.

## Efeitos primários e secundários

- **Efeito principal:** empurra o alvo verticalmente (launch com fogos de artifício).\n  - Direção (Y) = `1.0F + extra + pAmplifier` (multiplicador do push).\n  - `extra = 1` se o fonte indireta tem vento (CuriosFinder "windy robes").\n- **Efeitos secundários:** toca o som `SoundEvents.FIREWORK_ROCKET_LAUNCH` no alvo; envia pacote de rede `SPlayWorldSoundPacket` para todos (ao servidor).\n- **Separar solicitação de efeito de efeito realmente aplicado:** solicitação = consumo do brew; efeito aplicado = empurrão (push) do alvo.

## Parâmetros e fórmulas exatos

- **ID do efeito:** `launch` (prefixo de registro `effect.goety.launch`).
- **Custo de alma (soul cost):** configurado via `BrewConfig.LaunchCost.get()` — valor padrão **25** (range [1, Integer.MAX_VALUE]).
- **Capacidade extra:** não aplicável (construtor sem parâmetros de capacity).
- **Categoria:** `MobEffectCategory.NEUTRAL` (neutro).
- **Cor do efeito:** `11717841` (0xB2E3F9) — cor RGB aplicada ao ícone/partículas.
- **Duração:** não especificada no bytecode observado; efeitos brew padrão usam duração definida pela bebida/registro.
- **Alcance:** consumo (bebida).
- **Tipo de alvo:** LivingEntity.
- **Dano/tipo de dano:** N/A — não causa dano direto.
- **Cooldown:** N/A — não definido.
- **Cargas:** N/A.
- **Limites e unidades:** empurrão usa Y = `1.0F + extra + pAmplifier`; `extra` ∈ {0,1}.

## Grafo técnico e consumidores

- **Classe:** `com.Polarice3.Goety.common.effects.brew.LaunchBrewEffect`
- **Superclasse:** `com.Polarice3.Goety.common.effects.brew.BrewEffect`
- **Construtor:** `LaunchBrewEffect()` chama `super("launch", (Integer)BrewConfig.LaunchCost.get(), MobEffectCategory.NEUTRAL, 11717841)`.
- **Método principal:** `applyEntityEffect(LivingEntity pTarget, @Nullable Entity pSource, @Nullable Entity pIndirectSource, int pAmplifier)`:\n  - Se alvo não é cliente, envia `SPlayWorldSoundPacket` para todos.\n  - Toca som no alvo.\n  - `int extra = 0`; se `pIndirectSource instanceof LivingEntity livingEntity && CuriosFinder.hasWindyRobes(livingEntity)`, `extra = 1`.\n  - `MobUtil.push(pTarget, 0.0, 1.0F + extra + pAmplifier, 0.0)`.
- **Registries/Recursos:** `BrewEffects` registry; `BrewConfig.LaunchCost`; `Items.FIREWORK_ROCKET` como ingrediente catalisador; CuriosFinder (windy robes check).
- **Callsites relevantes:** consumo de brew → `LaunchBrewEffectInstance` aplica efeito → `LaunchBrewEffect.applyEntityEffect` → push do alvo.
- **Offsets/instruções JVM** (do bytecode do JAR instalado):\n  - Construtor: `aload_0`, `ldc \"launch\"`, `getstatic BrewConfig.LaunchCost`, `checkcast Integer`, `intValue`, `getstatic MobEffectCategory.NEUTRAL`, `ldc 11717841`, `invokespecial BrewEffect(...)`, `return`.\n  - `applyEntityEffect`: verifica cliente, toca som, verifica `pIndirectSource instanceof LivingEntity`, chama `CuriosFinder.hasWindyRobes`, chama `MobUtil.push` com Y = `1.0F + extra + pAmplifier`.

## Autoria, estado e persistência

- **Author/Proprietário:** Polarice3 (autor do mod Goety).
- **Owner/Caster:** Não aplica (efeito é auto-aplicado ao consumir brew).
- **Target:** LivingEntity alvo.
- **Atribuição de dano/NBT:** nenhum dano; push altera posição do alvo.
- **Sincronização de rede:** envio do pacote de som para todos; push do alvo é executado no servidor e sincronizado.
- **Reload/descartar:** push imediato; sem persistência.

## Interoperabilidade e design de perks

- **Parâmetros que perks poderiam alterar:** custo de alma (25), empurrão (Y = 1.0F + extra + pAmplifier), condição de windy robes.
- **Authority do provider:** Goety é a autoridade sobre CuriosFinder (windy robes check) e MobUtil.push.
- **Riscos causalmente observáveis:** perks que alteram posições (push) ou comportamento de CuriosFinder podem alterar o push; ponto observável sem homologação de API.
- **Como localizar o ponto no código:** classe `LaunchBrewEffect` no pacote `com.Polarice3.Goety.common.effects.brew`; método `applyEntityEffect` é o entry point observável.

## Validação e pendências

- **Evidências reproduzíveis:**\n  - `Get-FileHash -Algorithm SHA256 \"goety-3.2.3.jar\"` → `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`\n  - `jar tf goety-3.2.3.jar` — confirma presença de `LaunchBrewEffect.class`\n  - `javap -classpath goety-3.2.3.jar -p -s -c com.Polarice3.Goety.common.effects.brew.LaunchBrewEffect` — confere assinaturas e offsets (confirmado: construtor sem parâmetros, isInstantenous `()Z`, canLinger `()Z`, applyEntityEffect `(Lnet/minecraft/world/entity/LivingEntity;Lnet/minecraft/world/entity/Entity;Lnet/minecraft/world/entity/Entity;I)V`)\n  - Fonte: `scratch/goety-decomp/com/Polarice3/Goety/common/effects/brew/LaunchBrewEffect.java`\n- **Testes existentes:** nenhum teste físico (cliente/servidor) executado nesta etapa.\n- **Limites do contrato:** comportamento com CuriosFinder/vento não testado; interação com perks que alteram push não testada.\n- **Próximos testes necessários:** validação física em ambiente modpack (consumir brew launch, verificar empurrão do alvo e toque de som).