# Goety 3.2.3 — `shear_brew_effect`

Status: **🟡 EM CATALOGAÇÃO** — contrato técnico estático verificado via bytecode e decompilação; física não testada em jogo.

## Identidade e proveniência

- **Provider:** Goety (mod id `goety`).
- **JAR instalado e auditado:** `goety-3.2.3.jar` (NeoForge/Minecraft 1.21.1); SHA-256 `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`.
- **Identidade de efeito no artefato:** `shear` — efeito de brew registrado em `BrewEffects` via construtor `ShearBrewEffect(int soulCost)` com ingrediente `Items.SHEARS`.
- **Tipo:** BrewEffect (efeito de brew/preparação mágica).
- **Posição no inventário:** N/A — efeito de brew ativado por consumo da bebida.
- **Aquisição documental:** Registrado em `BrewEffects.java` (linha ~587): `this.register(new ShearBrewEffect((Integer)BrewConfig.ShearCost.get()), Items.SHEARS);`.

## Ativação, causalidade e condições

- **Efeito instantâneo:** `isInstantenous()` retorna `true` (opcode `iconst_1`, `ireturn`).
- **Pode persistir (linger):** `canLinger()` retorna `true` (opcode `iconst_1`, `ireturn`).
- **Gatilho:** ativação de efeito de brew contra LivingEntity (`applyEntityEffect`).
- **Condições e filtros de alvo (`applyEntityEffect`):**\n  - Verifica se o alvo é `IShearable`.\n  - Obtém o jogador do pIndirectSource (se for Player).\n  - Cria um ItemStack de tesoura (`Items.SHEARS`).\n  - Verifica se o alvo é tosquiável: `shearable.isShearable(player, shears, pTarget.level(), pTarget.blockPosition())`.
- **Resultado se condição falhar:** não são dropados itens (efeito não aplicado).

## Efeitos primários e secundários

- **Efeito principal:** tosquia o alvo, dropando itens de tosa conforme `IShearable.onSheared`.\n  - `shearable.isShearable(player, shears, level, pos)` — verifica se pode ser tosquiado.\n  - `shearable.onSheared(player, shears, level, pos)` — obtém a lista de drops.\n  - Cada drop é spawnado na localização do alvo com movimento aleatório (jitter).
- **Efeitos secundários:** nenhum efeito adicional; o efeito é concedido instantaneamente e pode linger enquanto o brew durar.
- **Separar solicitação de efeito de efeito realmente aplicado:** solicitação = consumo do brew; efeito aplicado = tosa do alvo conforme `IShearable`.

## Parâmetros e fórmulas exatos

- **ID do efeito:** `shear` (prefixo de registro `effect.goety.shear`).
- **Custo de alma (soul cost):** configurado via `BrewConfig.ShearCost.get()` — valor padrão **10** (range [1, Integer.MAX_VALUE]).
- **Capacidade extra:** não aplicável (construtor com apenas soulCost).
- **Categoria:** `MobEffectCategory.BENEFICIAL` (benéfico).
- **Cor do efeito:** `7288107` (0x6F5FFF) — cor RGB aplicada ao ícone/partículas.
- **Duração:** não especificada no bytecode observado; efeitos brew padrão usam duração definida pela bebida/registro.
- **Alcance:** consumo (bebida).
- **Tipo de alvo:** `IShearable` (interface de entidade tosquiável).
- **Dano/tipo de dano:** N/A — não causa dano direto.
- **Cooldown:** N/A — não definido.
- **Cargas:** N/A.
- **Limites e unidades:** Nenhum limite adicional; efeito tosquia se `isShearable` retornar true.

## Grafo técnico e consumidores

- **Classe:** `com.Polarice3.Goety.common.effects.brew.ShearBrewEffect`
- **Superclasse:** `com.Polarice3.Goety.common.effects.brew.BrewEffect`
- **Construtor:** `ShearBrewEffect(int soulCost)` chama `super("shear", soulCost, MobEffectCategory.BENEFICIAL, 7288107)`.
- **Método principal:** `applyEntityEffect(LivingEntity pTarget, @Nullable Entity pSource, @Nullable Entity pIndirectSource, int pAmplifier)`:\n  - Verifica `pTarget instanceof IShearable shearable`.\n  - Obtém o jogador: `Player player = pIndirectSource instanceof Player ? (Player)pIndirectSource : null`.\n  - Cria `new ItemStack(Items.SHEARS)`.\n  - Verifica `shearable.isShearable(player, shears, pTarget.level(), pTarget.blockPosition())`.\n  - Obtém `drops = shearable.onSheared(player, shears, pTarget.level(), pTarget.blockPosition())`.\n  - Para cada drop, spawn ItemEntity com movimento aleatório.
- **Registries/Recursos:** `BrewEffects` registry; `BrewConfig.ShearCost`; `Items.SHEARS` como ingrediente catalisador; `IShearable` (NeoForge interface).
- **Callsites relevantes:** consumo de brew → `ShearBrewEffectInstance` aplica efeito → `ShearBrewEffect.applyEntityEffect` → tosa do alvo conforme `IShearable`.
- **Offsets/instruções JVM** (do bytecode do JAR instalado):\n  - Construtor: `aload_0`, `ldc \"shear\"`, `iload_1`, `getstatic BrewConfig.ShearCost`, `checkcast Integer`, `intValue`, `getstatic MobEffectCategory.BENEFICIAL`, `ldc 7288107`, `invokespecial BrewEffect(...)`, `return`.\n  - `applyEntityEffect`: `aload_1 instanceof IShearable`, `ifne` (continua se tosquiável), `pIndirectSource instanceof Player`, `ifne`, `new ItemStack(Items.SHEARS)`, `shearable.isShearable(...)`, `shearable.onSheared(...)`, `spawnAtLocation`.

## Autoria, estado e persistência

- **Author/Proprietário:** Polarice3 (autor do mod Goety).
- **Owner/Caster:** Não aplica (efeito é auto-aplicado ao consumir brew).
- **Target:** `IShearable` alvo (servidor).
- **Atribuição de dano/NBT:** nenhum dano; apenas tosa e drop de itens.
- **Sincronização de rede:** o efeito é sincronizado como qualquer outro MobEffect; tosa e drops são sincronizados automaticamente.
- **Reload/descartar:** tosa e drops imediatos; sem persistência após aplicação.

## Interoperabilidade e design de perks

- **Parâmetros que perks poderiam alterar:** custo de alma (10), jogador (se o pIndirectSource é player), drops da tosa (via `IShearable.onSheared`).
- **Authority do provider:** Goety é a autoridade sobre quais entidades são afetadas e como a tosa é aplicada.
- **Riscos causalmente observáveis:** perks que alteram IA de jogador ou comportamento de tosa podem entrar em conflito; ponto observável sem homologação de API.
- **Como localizar o ponto no código:** classe `ShearBrewEffect` no pacote `com.Polarice3.Goety.common.effects.brew`; método `applyEntityEffect` é o entry point observável.

## Validação e pendências

- **Evidências reproduzíveis:**\n  - `Get-FileHash -Algorithm SHA256 \"goety-3.2.3.jar\"` → `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`\n  - `jar tf goety-3.2.3.jar` — confirma presença de `ShearBrewEffect.class`\n  - `javap -classpath goety-3.2.3.jar -p -s -c com.Polarice3.Goety.common.effects.brew.ShearBrewEffect` — confere assinaturas e offsets (confirmado: construtor `(I)V`, isInstantenous `()Z`, canLinger `()Z`, applyEntityEffect `(Lnet/minecraft/world/entity/LivingEntity;Lnet/minecraft/world/entity/Entity;Lnet/minecraft/world/entity/Entity;I)V`)\n  - Fonte: `scratch/goety-decomp/com/Polarice3/Goety/common/effects/brew/ShearBrewEffect.java`\n- **Testes existentes:** nenhum teste físico (cliente/servidor) executado nesta etapa.\n- **Limites do contrato:** comportamento de diferentes tipos de entidade tosquiável não investigado; interação com perks que alteram tosa não testada.\n- **Próximos testes necessários:** validação física em ambiente modpack (consumir brew shear, verificar tosa do alvo conforme `IShearable`); teste com diferentes tipos de entidades tosquiáveis (ovelhas, etc.).