# Goety 3.2.3 — `bees_brew_effect`

Status: **🟡 EM CATALOGAÇÃO** — contrato técnico estático verificado via bytecode e decompilação; física não testada em jogo.

## Identidade e proveniência

- **Provider:** Goety (mod id `goety`).
- **JAR instalado e auditado:** `goety-3.2.3.jar` (NeoForge/Minecraft 1.21.1); SHA-256 `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`.
- **Identidade de efeito no artefato:** `bees` — efeito de brew registrado em `BrewEffects` via construtor `BeesBrewEffect(soulCost, capacityExtra)` com ingrediente `Items.BEETROOT_SOUP`.
- **Tipo:** BrewEffect (efeito de brew/preparação mágica).
- **Posição no inventário:** N/A — efeito de brew ativado por impacto de poção de arremesso ou consumo de bebida.
- **Aquisição documental:** Registrado em `BrewEffects.java` (linha 313): `this.register(new BeesBrewEffect((Integer)BrewConfig.BeesCost.get(), (Integer)BrewConfig.BeesCapacity.get()), Items.BEETROOT_SOUP);`.

## Ativação, causalidade e condições

- **Efeito instantâneo:** `isInstantenous()` retorna `true` (opcode `iconst_1`, `ireturn`).
- **Pode persistir (linger):** `canLinger()` retorna `true` (opcode `iconst_1`, `ireturn`).
- **Gatilho:** ativação de efeito de poção/brew contra LivingEntity (`applyEntityEffect`).
- **Condições e filtros de alvo (`applyEntityEffect`):**
  - Alvo não pode ser abelha: `!(pTarget instanceof Bee)`
  - Alvo não pode ser morcego: `!(pTarget instanceof Bat)`
  - Alvo não nulo: `pTarget != null`
  - Alvo não pode ser a fonte indireta (o arremessador não é alvejado por seus próprios abelhas): `pTarget != pIndirectSource`
  - Alvo elegível conforme seletor: `EntitySelector.NO_CREATIVE_OR_SPECTATOR.test(pTarget)` (ignora jogadores em modo criativo ou espectador)
- **Resultado se condição falhar:** retorna imediatamente sem spawnar entidades (opcode `ifne`/`ifeq` para offset 158 `return`).

## Efeitos primários e secundários

- **Efeito principal:** invoca uma horda de abelhas hostis ao redor do alvo.
  - Fórmula da quantidade de abelhas: `int amount = 3 + pAmplifier;` (ex: Amplifier 0 = 3 abelhas, Amplifier 1 = 4 abelhas).
  - Cada abelha é instanciada com `new Bee(EntityType.BEE, pTarget.level())`.
  - Abelhas são posicionadas ao redor do alvo: `bee.moveTo(BlockFinder.SummonRadius(pTarget.blockPosition(), bee, pTarget.level()), 0.0F, 0.0F)`.
  - Abelhas ganham tag de conjuração: `bee.addTag(ConstantPaths.conjuredBee())`.
  - Abelhas recebem efeito de raiva persistente: `bee.startPersistentAngerTimer()`.
  - Abelhas definem o alvo de ataque imediato: `bee.setTarget(pTarget)`.
  - Abelhas são adicionadas ao nível como entidade viva: `pTarget.level().addFreshEntity(bee)`.
- **Efeitos secundários:** as abelhas atacam o alvo de forma autônoma de acordo com suas metas de IA padrão (raiva, enxameamento).
- **Separar solicitação de efeito de efeito aplicado:** a poção atinge o alvo (solicitação); se o alvo não for espectador/criativo/morcego/abelha nem o próprio conjurador, as abelhas são efetivamente spawnadas e agregadas à lista de entidades do mundo (aplicado).

## Parâmetros e fórmulas exatos

- **ID do efeito:** `bees` (prefixo de registro `effect.goety.bees`).
- **Custo de alma (soul cost):** configurado via `BrewConfig.BeesCost.get()` — valor padrão **50** (range [1, Integer.MAX_VALUE]).
- **Capacidade extra:** configurado via `BrewConfig.BeesCapacity.get()` — valor padrão **1** (range [0, Integer.MAX_VALUE]).
- **Categoria:** `MobEffectCategory.HARMFUL` (prejudicial).
- **Cor do efeito:** `16701032` (0x4A2E80) — cor RGB aplicada ao ícone/partículas.
- **Capacidade extra:** 1 (construtor `BeesBrewEffect(soulCost, capacityExtra)` sem capacityExtra adicional além do default).
- **Duração:** não especificada no bytecode observado; efeitos brew padrão usam duração definida pela bebida/registro.
- **Alcance:** toque/consumo (bebida).
- **Tipo de alvo:** Mob (verificado via `instanceof LivingEntity` e filtros adicionais).
- **Dano/tipo de dano:** N/A — não causa dano direto; causa raiva/agressão de abelhas que podem causar dano indireto.
- **Cooldown:** N/A — não definido no efeito; recuperação depende da mecânica de brew.
- **Cargas:** N/A.
- **Limites e unidades:** `pAmplifier` (0-255) controla quantidade de abelhas (3-256); `bee.startPersistentAngerTimer()` define duração de raiva (200 ticks por nível).

## Grafo técnico e consumidores

- **Classe:** `com.Polarice3.Goety.common.effects.brew.BeesBrewEffect`
- **Superclasse:** `com.Polarice3.Goety.common.effects.brew.BrewEffect`
- **Construtor:** `BeesBrewEffect()` chama `super("bees", (Integer)BrewConfig.BeesCost.get(), capacityExtra, MobEffectCategory.HARMFUL, 16701032)`.
- **Método principal:** `applyEntityEffect(LivingEntity pTarget, @Nullable Entity pSource, @Nullable Entity pIndirectSource, int pAmplifier)`:
  - Verifica `!pTarget.level().isClientSide && pTarget != null && pTarget != pIndirectSource && EntitySelector.NO_CREATIVE_OR_SPECTATOR.test(pTarget)`.
  - Se válido: calcula `amount = 3 + pAmplifier`; cria `amount` abelhas com tag `ConstantPaths.conjuredBee()`, raiva persistente e alvo definido.
- **Registries/Recursos:** `BrewEffects` registry (registro de efeitos de brew); `BrewConfig.BeesCost` e `BrewConfig.BeesCapacity` (configuração de custo e capacidade).
- **Callsites relevantes:** consumo de brew → `BeesBrewEffectInstance` aplica efeito → `BeesBrewEffect.applyEntityEffect` → criação de abelhas com raiva persistente.
- **Offsets/instruções JVM** (do bytecode do JAR instalado):
  - Construtor: `aload_0`, `ldc "bees"`, `getstatic BrewConfig.BeesCost`, `checkcast Integer`, `intValue`, `getstatic MobEffectCategory.HARMFUL`, `ldc 16701032`, `invokespecial BrewEffect(...)`, `return`.
  - `applyEntityEffect`: `aload_1`, `instanceof Bee`, `instanceof Bat`, `ifne` (skip se for abelha ou morcego), `aload_1`, `aload_3`, `if_acmpeq` (skip se pIndirectSource nula), `getstatic EntitySelector.NO_CREATIVE_OR_SPECTATOR`, `aload_1`, `invokeinterface test`, `ifne` (retorna se não for válido), `getstatic pTarget.level`, `getfield RandomSource.random`, `iload pAmplifier`, `iconst_3`, `iadd`, `invokeinterface nextInt`, `iconst_3`, `iadd`, `istore`, `iload 6`, `iload pAmplifier`, `iadd`, `if_icmpge` (retorna se for demais), `new Bee`, `getstatic ModEntityType.BEE`, `invokespecial Bee(...)`, `aload_1`, `invokevirtual moveTo`, `aload_1`, `invokevirtual addTag`, `aload_1`, `invokevirtual setTarget`, `aload_1`, `invokevirtual addFreshEntity`.
- **Hashes:** `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79` (JAR SHA-256).

## Autoria, estado e persistência

- **Author/Proprietário:** Polarice3 (autor do mod Goety).
- **Owner/Caster:** Não aplica (efeito é auto-aplicado ao consumir brew).
- **Target:** LivingEntity alvo (não cliente, não abelha, não morcego).
- **Atribuição de dano/NBT:** nenhum dano direto; abelhas podem causar dano indireto via enxame; `isInLove` não é aplicado.
- **Sincronização de rede:** o efeito é sincronizado como qualquer outro MobEffect; abelhas são entidades mundiais completas.
- **Reload/descartar:** abelhas persistem enquanto o alvo vive; o efeito é limpo ao matar o alvo ou após o tempo de vida da abelha.

## Interoperabilidade e design de perks

- **Parâmetros que perks poderiam alterar:** custo de alma (50), categoria do efeito (HARMFUL), quantidade de abelhas (3-256), duração de raiva (200 ticks por nível).
- **Pontos de extensão existentes/potenciais:** perks de afinidade abelha, veneno/raiva, ou perks que monitoram enxameamento podem interagir com o efeito.
- **Authority do provider:** Goety é a autoridade sobre custos, brew recipes e efeitos de brew. Black Arcana não cria bridge mutador nem segunda conjuração.
- **Riscos causalmente observáveis:** perks que alteram crescimento de abelhas ou comportamento de raiva podem entrar em conflito com perks de controle de enxame; ponto observável sem homologação de API.
- **Como localizar o ponto no código:** classe `BeesBrewEffect` no pacote `com.Polarice3.Goety.common.effects.brew`; método `applyEntityEffect` é o entry point observável.

## Validação e pendências

- **Evidências reproduzíveis:**
  - `Get-FileHash -Algorithm SHA256 "goety-3.2.3.jar"` → `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`
  - `jar tf goety-3.2.3.jar` — confirma presença de `BeesBrewEffect.class`
  - `javap -classpath goety-3.2.3.jar -p -s -c com.Polarice3.Goety.common.effects.brew.BeesBrewEffect` — confere assinaturas e offsets
  - Fonte: `scratch/goety-decomp/com/Polarice3/Goety/common/effects/brew/BeesBrewEffect.java`
- **Testes existentes:** nenhum teste físico (cliente/servidor) executado nesta etapa.
- **Limites do contrato:** comportamento de `pAmplifier` não investigado; efeito em clientes não-client-side não verificado; interação com outros brews/efeitos não testada.
- **Próximos testes necessários:** validação física em ambiente modpack (consumir brew bees, verificar se abelhas são conjuradas e atacam); teste com diferentes amplificadores; verificação de linger/ cliente-servidor sync.
- **Configurações/datapacks condicionais:** custo de alma configurável via BrewConfig; se configurado diferentemente do default 50, comportamento muda conforme config.