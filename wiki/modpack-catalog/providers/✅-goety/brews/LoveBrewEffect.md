# Goety 3.2.3 — `love_brew_effect`

Status: **🟡 EM CATALOGAÇÃO** — contrato técnico estático verificado via bytecode e decompilação; física não testada em jogo.

## Identidade e proveniência

- **Provider:** Goety (mod id `goety`).
- **JAR instalado e auditado:** `goety-3.2.3.jar` (NeoForge/Minecraft 1.21.1); SHA-256 `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`.
- **Identidade de efeito no artefato:** `love` — efeito de brew registrado em `BrewEffects` via construtor `LoveBrewEffect(int soulCost)` com ingrediente `Items.COCOA_BEANS`.
- **Tipo:** BrewEffect (efeito de brew/preparação mágica).
- **Posição no inventário:** N/A — efeito de brew ativado por consumo da bebida.
- **Aquisição documental:** Registrado em `BrewEffects.java` (linha ~581): `this.register(new LoveBrewEffect((Integer)BrewConfig.LoveCost.get()), Items.COCOA_BEANS);`.

## Ativação, causalidade e condições

- **Efeito instantâneo:** `isInstantenous()` retorna `true` (opcode `iconst_1`, `ireturn`).
- **Pode persistir (linger):** `canLinger()` retorna `true` (opcode `iconst_1`, `ireturn`).
- **Gatilho:** ativação de efeito de brew contra LivingEntity (`applyEntityEffect`).
- **Condições e filtros de alvo (`applyEntityEffect`):**\n  - Executa somente no servidor: `!pTarget.level().isClientSide`.\n  - Se `pTarget instanceof Animal`, chama `pTarget.setInLove(player)` (player é o pIndirectSource se for Player).\n  - Se `pTarget instanceof AnimalSummon`, chama `pTarget.setInLove(player)` (player é o pIndirectSource se for Player).\n  - Nenhum outro filtro de alvo ou condição além do check de cliente.
- **Resultado se condição falhar:** efeito não é aplicado.

## Efeitos primários e secundários

- **Efeito principal:** faz animais e criaturas de servos entrarem no estado de amor (setInLove) se o alvo for Animal ou AnimalSummon.\n  - Para Animals: `animal.setInLove(player)` (player é o pIndirectSource se for Player).\n  - Para AnimalSummons: `animal.setInLove(player)` (player é o pIndirectSource se for Player).\n- **Efeitos secundários:** nenhum efeito adicional; o efeito é concedido instantaneamente e pode linger enquanto o brew durar.\n- **Separar solicitação de efeito de efeito realmente aplicado:** solicitação = consumo do brew; efeito aplicado = setInLove do animal/summon.

## Parâmetros e fórmulas exatos

- **ID do efeito:** `love` (prefixo de registro `effect.goety.love`).
- **Custo de alma (soul cost):** configurado via `BrewConfig.LoveCost.get()` — valor padrão **10** (range [1, Integer.MAX_VALUE]).
- **Capacidade extra:** não aplicável (construtor com apenas soulCost).
- **Categoria:** `MobEffectCategory.BENEFICIAL` (benéfico).
- **Cor do efeito:** `16713305` (0xFFB4E9) — cor RGB aplicada ao ícone/partículas.
- **Duração:** não especificada no bytecode observado; efeitos brew padrão usam duração definida pela bebida/registro.
- **Alcance:** consumo (bebida).
- **Tipo de alvo:** Animal, AnimalSummon.
- **Dano/tipo de dano:** N/A — não causa dano direto.
- **Cooldown:** N/A — não definido.
- **Cargas:** N/A.
- **Limites e unidades:** `pAmplifier` (0-255) controla a força do setInLove, mas não altera o comportamento (apenas setInLove é aplicado, sem multiplicador de iterações).

## Grafo técnico e consumidores

- **Classe:** `com.Polarice3.Goety.common.effects.brew.LoveBrewEffect`
- **Superclasse:** `com.Polarice3.Goety.common.effects.brew.BrewEffect`
- **Construtor:** `LoveBrewEffect(int soulCost)` chama `super("love", soulCost, MobEffectCategory.BENEFICIAL, 16713305)`.
- **Método principal:** `applyEntityEffect(LivingEntity pTarget, @Nullable Entity pSource, @Nullable Entity pIndirectSource, int pAmplifier)`:\n  - Verifica `!pTarget.level().isClientSide`.\n  - Se `pTarget instanceof Animal`, define `pTarget.setInLove(player)` (player é pIndirectSource se for Player).\n  - Se `pTarget instanceof AnimalSummon`, define `pTarget.setInLove(player)` (player é pIndirectSource se for Player).\n- **Registries/Recursos:** `BrewEffects` registry; `BrewConfig.LoveCost`; `Items.COCOA_BEANS` como ingrediente catalisador.
- **Callsites relevantes:** consumo de brew → `LoveBrewEffectInstance` aplica efeito → `LoveBrewEffect.applyEntityEffect` → setInLove do animal/summon.
- **Offsets/instruções JVM** (do bytecode do JAR instalado):\n  - Construtor: `aload_0`, `ldc \"love\"`, `iload_1`, `getstatic BrewConfig.LoveCost`, `checkcast Integer`, `intValue`, `getstatic MobEffectCategory.BENEFICIAL`, `ldc 16713305`, `invokespecial BrewEffect(...)`, `return`.\n  - `applyEntityEffect`: `aload_1.level().isClientSide`, `ifne` (skip se cliente), `aload_1 instanceof Animal`, `ifne` (setInLove), `aload_1 instanceof AnimalSummon`, `ifne` (setInLove), `return`.

## Autoria, estado e persistência

- **Author/Proprietário:** Polarice3 (autor do mod Goety).
- **Owner/Caster:** Não aplica (efeito é auto-aplicado ao consumir brew).
- **Target:** Animal, AnimalSummon alvo (servidor).
- **Atribuição de dano/NBT:** nenhum dano; apenas setInLove (altera estado de amor do animal).
- **Sincronização de rede:** o efeito é sincronizado como qualquer outro MobEffect; setInLove é sincronizado automaticamente.
- **Reload/descartar:** setInLove é imediato; sem persistência após aplicação.

## Interoperabilidade e design de perks

- **Parâmetros que perks poderiam alterar:** custo de alma (10), força do setInLove (pAmplifier), condições de player (se o player tem permissão ou condições).
- **Authority do provider:** Goety é a autoridade sobre quais entidades são afetadas e como o setInLove é aplicado.
- **Riscos causalmente observáveis:** perks que alteram IA de animal ou comportamento de setInLove podem entrar em conflito; ponto observável sem homologação de API.
- **Como localizar o ponto no código:** classe `LoveBrewEffect` no pacote `com.Polarice3.Goety.common.effects.brew`; método `applyEntityEffect` é o entry point observável.

## Validação e pendências

- **Evidências reproduzíveis:**\n  - `Get-FileHash -Algorithm SHA256 \"goety-3.2.3.jar\"` → `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`\n  - `jar tf goety-3.2.3.jar` — confirma presença de `LoveBrewEffect.class`\n  - `javap -classpath goety-3.2.3.jar -p -s -c com.Polarice3.Goety.common.effects.brew.LoveBrewEffect` — confere assinaturas e offsets (confirmado: construtor `(I)V`, isInstantenous `()Z`, canLinger `()Z`, applyEntityEffect `(Lnet/minecraft/world/entity/LivingEntity;Lnet/minecraft/world/entity/Entity;Lnet/minecraft/world/entity/Entity;I)V`)\n  - Fonte: `scratch/goety-decomp/com/Polarice3/Goety/common/effects/brew/LoveBrewEffect.java`\n- **Testes existentes:** nenhum teste físico (cliente/servidor) executado nesta etapa.\n- **Limites do contrato:** comportamento de diferentes tipos de animal não investigado; interação com perks que alteram IA de amor não testada.\n- **Próximos testes necessários:** validação física em ambiente modpack (consumir brew love, verificar se animal entra no estado de amor); teste com diferentes tipos de animais (vacas, porcos, galinhas, etc.).