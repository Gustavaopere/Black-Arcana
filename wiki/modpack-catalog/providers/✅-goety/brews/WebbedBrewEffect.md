# Goety 3.2.3 — `webbed_brew_effect`

Status: **🟡 EM CATALOGAÇÃO** — contrato técnico estático verificado via bytecode e decompilação; física não testada em jogo.

## Identidade e proveniência

- **Provider:** Goety (mod id `goety`).
- **JAR instalado e auditado:** `goety-3.2.3.jar` (NeoForge/Minecraft 1.21.1); SHA-256 `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`.
- **Identidade de efeito no artefato:** `webbed` — efeito de brew registrado em `BrewEffects` via construtor `WebbedBrewEffect(int soulCost, int cap)` com ingrediente `ModBlocks.SPIDER_NEST.asItem()`.
- **Tipo:** BrewEffect (efeito de brew/preparação mágica).
- **Posição no inventário:** N/A — efeito de brew ativado por impacto de poção/brew ou consumo de bebida.
- **Aquisição documental:** Registrado em `BrewEffects.java` (linha ~593): `this.register(new WebbedBrewEffect((Integer)BrewConfig.WebbedCost.get(), (Integer)BrewConfig.WebbedCapacity.get()), ((Block)ModBlocks.SPIDER_NEST.get()).asItem());`.

## Ativação, causalidade e condições

- **Efeito instantâneo:** `isInstantenous()` retorna `true` (opcode `iconst_1`, `ireturn`).
- **Pode persistir (linger):** `canLinger()` retorna `true` (opcode `iconst_1`, `ireturn`).
- **Gatilho:** ativação de efeito de brew contra LivingEntity (`applyEntityEffect`).
- **Condições e filtros de alvo (`applyEntityEffect`):**\n  - Nenhum check de servidor; executa tanto no cliente quanto no servidor (usando `level.setBlockAndUpdate`).\n  - Posiciona cobweb sempre na posição do alvo: `level.setBlockAndUpdate(pTarget.blockPosition(), Blocks.COBWEB.defaultBlockState())`.\n  - Para cada posição na esfera ao redor do alvo (raio `pAmplifier + 1`):\n    - Se posição é ar e `level.random.nextFloat() <= 0.25F + pAmplifier / 10.0F`, posiciona cobweb.
- **Resultado se condição falhar:** apenas o cobweb na posição do alvo é posicionado; posições na esfera que falham o teste probabilístico permanecem inalteradas.

## Efeitos primários e secundários

- **Efeito principal:** posiciona cobwebs ao redor do alvo.\n  - Sempre posiciona cobweb na posição exata do alvo.\n  - Para cada posição na esfera (raio `pAmplifier + 1`), chance de `0.25F + pAmplifier / 10.0F` de posicionar cobweb (se ar).
- **Efeitos secundários:** nenhum efeito adicional; cobwebs podem prender entidades na área.
- **Separar solicitação de efeito de efeito realmente aplicado:** solicitação = impacto/consumo do brew; efeito aplicado = posicionamento de cobwebs conforme fórmula probabilística.

## Parâmetros e fórmulas exatos

- **ID do efeito:** `webbed` (prefixo de registro `effect.goety.webbed`).
- **Custo de alma (soul cost):** configurado via `BrewConfig.WebbedCost.get()` — valor padrão **50** (range [1, Integer.MAX_VALUE]).
- **Capacidade extra:** configurado via `BrewConfig.WebbedCapacity.get()` — valor padrão **1** (range [0, Integer.MAX_VALUE]).
- **Categoria:** `MobEffectCategory.HARMFUL` (prejudicial).
- **Cor do efeito:** `12898002` (0xC4F872) — cor RGB aplicada ao ícone/partículas.
- **Duração:** não especificada no bytecode observado; efeitos brew padrão usam duração definida pela bebida/registro.
- **Alcance:** esfera ao redor do alvo.
- **Tipo de alvo:** LivingEntity e blocos ao redor.
- **Dano/tipo de dano:** N/A — não causa dano direto.
- **Cooldown:** N/A — não definido.
- **Cargas:** N/A.
- **Limites e unidades:** `pAmplifier` (0-255) controla raio da esfera (`amplifier + 1`) e probabilidade (`0.25F + amplifier / 10.0F`).

## Grafo técnico e consumidores

- **Classe:** `com.Polarice3.Goety.common.effects.brew.WebbedBrewEffect`
- **Superclasse:** `com.Polarice3.Goety.common.effects.brew.BrewEffect`
- **Construtor:** `WebbedBrewEffect(int soulCost, int cap)` chama `super("webbed", soulCost, cap, MobEffectCategory.HARMFUL, 12898002)`.
- **Método principal:** `applyEntityEffect(LivingEntity pTarget, @Nullable Entity pSource, @Nullable Entity pIndirectSource, int pAmplifier)`:\n  - `level.setBlockAndUpdate(pTarget.blockPosition(), Blocks.COBWEB.defaultBlockState())` — sempre posiciona cobweb no alvo.\n  - Loop `getSpherePos(pTarget.blockPosition(), pAmplifier + 1)`: posiciona cobweb com probabilidade `0.25F + pAmplifier / 10.0F` se posição for ar.
- **Registries/Recursos:** `BrewEffects` registry; `BrewConfig.WebbedCost`, `BrewConfig.WebbedCapacity`; `ModBlocks.SPIDER_NEST` como ingrediente catalisador; `Blocks.COBWEB` (bloco vanilla).
- **Callsites relevantes:** consumo de brew → `WebbedBrewEffectInstance` aplica efeito → `WebbedBrewEffect.applyEntityEffect` → posiciona cobwebs.
- **Offsets/instruções JVM** (do bytecode do JAR instalado):\n  - Construtor: `aload_0`, `ldc \"webbed\"`, `iload_1`, `iload_2`, `getstatic MobEffectCategory.HARMFUL`, `ldc 12898002`, `invokespecial BrewEffect(...)`, `return`.\n  - `applyEntityEffect`: `setBlockAndUpdate` com `Blocks.COBWEB`, `getSpherePos`, `isAir`, `nextFloat <= 0.25F + pAmplifier / 10.0F`, `setBlockAndUpdate`.

## Autoria, estado e persistência

- **Author/Proprietário:** Polarice3 (autor do mod Goety).
- **Owner/Caster:** Não aplica (efeito é auto-aplicado ao consumir brew).
- **Target:** LivingEntity alvo e blocos ao redor.
- **Atribuição de dano/NBT:** nenhum dano; altera blocos no mundo (posiciona cobwebs).
- **Sincronização de rede:** posicionamento de blocos é sincronizado automaticamente pelo servidor.
- **Reload/descartar:** cobwebs persistem no mundo até serem removidas; efeito não tem persistência após aplicação.

## Interoperabilidade e design de perks

- **Parâmetros que perks poderiam alterar:** custo de alma (50), capacidade extra (1), raio da esfera (amplifier + 1), probabilidade de cobweb extra (0.25F + amplifier / 10.0F).
- **Authority do provider:** Goety é a autoridade sobre a fórmula probabilística e o posicionamento de cobwebs.
- **Riscos causalmente observáveis:** perks que alteram posicionamento de blocos ou probabilidades podem entrar em conflito; ponto observável sem homologação de API.
- **Como localizar o ponto no código:** classe `WebbedBrewEffect` no pacote `com.Polarice3.Goety.common.effects.brew`; método `applyEntityEffect` é o entry point observável.

## Validação e pendências

- **Evidências reproduzíveis:**\n  - `Get-FileHash -Algorithm SHA256 \"goety-3.2.3.jar\"` → `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`\n  - `jar tf goety-3.2.3.jar` — confirma presença de `WebbedBrewEffect.class`\n  - `javap -classpath goety-3.2.3.jar -p -s -c com.Polarice3.Goety.common.effects.brew.WebbedBrewEffect` — confere assinaturas e offsets (confirmado: construtor `(II)V`, isInstantenous `()Z`, canLinger `()Z`, applyEntityEffect `(Lnet/minecraft/world/entity/LivingEntity;Lnet/minecraft/world/entity/Entity;Lnet/minecraft/world/entity/Entity;I)V`)\n  - Fonte: `scratch/goety-decomp/com/Polarice3/Goety/common/effects/brew/WebbedBrewEffect.java`\n- **Testes existentes:** nenhum teste físico (cliente/servidor) executado nesta etapa.\n- **Limites do contrato:** comportamento em diferentes superfícies não investigado; interação com perks que alteram blocos não testada.\n- **Próximos testes necessários:** validação física em ambiente modpack (consumir brew webbed, verificar posicionamento de cobwebs conforme fórmula); teste com diferentes amplificadores e superfícies.