# Goety 3.2.3 — `saturation_brew_effect`

Status: **🟡 EM CATALOGAÇÃO** — contrato técnico estático verificado via bytecode e decompilação; física não testada em jogo.

## Identidade e proveniência

- **Provider:** Goety (mod id `goety`).
- **JAR instalado e auditado:** `goety-3.2.3.jar` (NeoForge/Minecraft 1.21.1); SHA-256 `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`.
- **Identidade de efeito no artefato:** `saturation` — efeito de brew registrado em `BrewEffects` via construtor `SaturationBrewEffect(int soulCost)` com ingrediente `Items.RABBIT_STEW`.
- **Tipo:** BrewEffect (efeito de brew/preparação mágica).
- **Posição no inventário:** N/A — efeito de brew ativado por consumo da bebida.
- **Aquisição documental:** Registrado em `BrewEffects.java` (linha ~584): `this.register(new SaturationBrewEffect((Integer)BrewConfig.SaturationCost.get()), Items.RABBIT_STEW);`.

## Ativação, causalidade e condições

- **Efeito instantâneo:** `isInstantenous()` retorna `true` (opcode `iconst_1`, `ireturn`).
- **Pode persistir (linger):** `canLinger()` retorna `true` (opcode `iconst_1`, `ireturn`).
- **Gatilho:** ativação de efeito de brew contra LivingEntity (`applyEntityEffect`).
- **Condições e filtros de alvo (`applyEntityEffect`):**\n  - Executa somente no servidor: `!pTarget.level().isClientSide`.\n  - Verifica se o alvo é `Player` e `!pTarget.hasEffect(MobEffects.SATURATION)`.\n  - Verifica que o player não está no cliente (`!player.level().isClientSide`).\n  - Aplica o efeito SATURATION ao player com intensidade `pAmplifier * 2 + 1`.
- **Resultado se condição falhar:** efeito não é aplicado.

## Efeitos primários e secundários

- **Efeito principal:** aumenta a fome do player ao consumir o brew de saturação.\n  - Fórmula: `player.getFoodData().eat(pAmplifier * 2 + 1, 1.0F)`.
  - `pAmplifier` (0-255) controla a quantidade de comida consumida (máximo 513).
- **Efeitos secundários:** nenhum efeito adicional; o efeito é concedido instantaneamente e pode linger enquanto o brew durar.
- **Separar solicitação de efeito de efeito realmente aplicado:** solicitação = consumo do brew; efeito aplicado = aumento de fome do player conforme fórmula.

## Parâmetros e fórmulas exatos

- **ID do efeito:** `saturation` (prefixo de registro `effect.goety.saturation`).
- **Custo de alma (soul cost):** configurado via `BrewConfig.SaturationCost.get()` — valor padrão **25** (range [1, Integer.MAX_VALUE]).
- **Capacidade extra:** não aplicável (construtor com apenas soulCost).
- **Categoria:** `MobEffectCategory.BENEFICIAL` (benéfico).
- **Cor do efeito:** `16262179` (0xF0C0B3) — cor RGB aplicada ao ícone/partículas.
- **Duração:** não especificada no bytecode observado; efeitos brew padrão usam duração definida pela bebida/registro.
- **Alcance:** consumo (bebida).
- **Tipo de alvo:** Player.
- **Dano/tipo de dano:** N/A — não causa dano direto.
- **Cooldown:** N/A — não definido.
- **Cargas:** N/A.
- **Limites e unidades:** `pAmplifier` (0-255) controla a quantidade de comida consumida (`pAmplifier * 2 + 1`).

## Grafo técnico e consumidores

- **Classe:** `com.Polarice3.Goety.common.effects.brew.SaturationBrewEffect`
- **Superclasse:** `com.Polarice3.Goety.common.effects.brew.BrewEffect`
- **Construtor:** `SaturationBrewEffect(int soulCost)` chama `super("saturation", soulCost, MobEffectCategory.BENEFICIAL, 16262179)`.
- **Método principal:** `applyEntityEffect(LivingEntity pTarget, @Nullable Entity pSource, @Nullable Entity pIndirectSource, int pAmplifier)`:\n  - Verifica `!pTarget.level().isClientSide` e `pTarget instanceof Player`.\n  - Verifica `!pTarget.hasEffect(MobEffects.SATURATION)`.\n  - Aplica o efeito SATURATION com intensidade `pAmplifier * 2 + 1`.
- **Registries/Recursos:** `BrewEffects` registry; `BrewConfig.SaturationCost`; `Items.RABBIT_STEW` como ingrediente catalisador.
- **Callsites relevantes:** consumo de brew → `SaturationBrewEffectInstance` aplica efeito → `SaturationBrewEffect.applyEntityEffect` → aumenta fome do player.
- **Offsets/instruções JVM** (do bytecode do JAR instalado):\n  - Construtor: `aload_0`, `ldc \"saturation\"`, `iload_1`, `getstatic BrewConfig.SaturationCost`, `checkcast Integer`, `intValue`, `getstatic MobEffectCategory.BENEFICIAL`, `ldc 16262179`, `invokespecial BrewEffect(...)`, `return`.\n  - `applyEntityEffect`: `aload_1.level().isClientSide`, `ifne` (skip se cliente), `aload_1 instanceof Player`, `ifne`, `aload_1.hasEffect(MobEffects.SATURATION)`, `ifne`, `player.getFoodData().eat(...)`.

## Autoria, estado e persistência

- **Author/Proprietário:** Polarice3 (autor do mod Goety).
- **Owner/Caster:** Não aplica (efeito é auto-aplicado ao consumir brew).
- **Target:** Player alvo (servidor).
- **Atribuição de dano/NBT:** nenhum dano; apenas altera fome do player (food data).
- **Sincronização de rede:** o efeito é sincronizado como qualquer outro MobEffect; aumento de fome é sincronizado automaticamente.
- **Reload/descartar:** aumento de fome é imediato; sem persistência após aplicação.

## Interoperabilidade e design de perks

- **Parâmetros que perks poderiam alterar:** custo de alma (25), quantidade de comida consumida (amplifier * 2 + 1), condições de player (se o player já tem SATURATION).
- **Authority do provider:** Goety é a autoridade sobre quais jogadores são afetados e como a fome é aumentada.
- **Riscos causalmente observáveis:** perks que alteram IA de jogador ou fome podem entrar em conflito; ponto observável sem homologação de API.
- **Como localizar o ponto no código:** classe `SaturationBrewEffect` no pacote `com.Polarice3.Goety.common.effects.brew`; método `applyEntityEffect` é o entry point observável.

## Validação e pendências

- **Evidências reproduzíveis:**\n  - `Get-FileHash -Algorithm SHA256 \"goety-3.2.3.jar\"` → `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`\n  - `jar tf goety-3.2.3.jar` — confirma presença de `SaturationBrewEffect.class`\n  - `javap -classpath goety-3.2.3.jar -p -s -c com.Polarice3.Goety.common.effects.brew.SaturationBrewEffect` — confere assinaturas e offsets (confirmado: construtor `(I)V`, isInstantenous `()Z`, canLinger `()Z`, applyEntityEffect `(Lnet/minecraft/world/entity/LivingEntity;Lnet/minecraft/world/entity/Entity;Lnet/minecraft/world/entity/Entity;I)V`)\n  - Fonte: `scratch/goety-decomp/com/Polarice3/Goety/common/effects/brew/SaturationBrewEffect.java`\n- **Testes existentes:** nenhum teste físico (cliente/servidor) executado nesta etapa.\n- **Limites do contrato:** comportamento de diferentes tipos de player não investigado; interação com perks que alteram fome não testada.\n- **Próximos testes necessários:** validação física em ambiente modpack (consumir brew saturation, verificar aumento de fome conforme fórmula); teste com diferentes amplificadores.