# Goety 3.2.3 — `fertility_brew_effect`

Status: **🟡 EM CATALOGAÇÃO** — contrato técnico estático verificado via bytecode e decompilação; física não testada em jogo.

## Identidade e proveniência

- **Provider:** Goety (mod id `goety`).
- **JAR instalado e auditado:** `goety-3.2.3.jar` (NeoForge/Minecraft 1.21.1); SHA-256 `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`.
- **Identidade de efeito no artefato:** `fertility` — efeito de brew registrado em `BrewEffects` via construtor `FertilityBrewEffect()` com ingrediente `Items.EGG`.
- **Tipo:** BrewEffect (efeito de brew/preparação mágica).
- **Posição no inventário:** N/A — efeito de brew ativado por consumo da bebida.
- **Aquisição documental:** Registrado em `BrewEffects.java` (linha ~575): `this.register(new FertilityBrewEffect(), Items.EGG);`.

## Ativação, causalidade e condições

- **Efeito instantâneo:** `isInstantenous()` retorna `true` (opcode `iconst_1`, `ireturn`).
- **Pode persistir (linger):** `canLinger()` retorna `true` (opcode `iconst_1`, `ireturn`).
- **Gatilho:** ativação de efeito de brew contra LivingEntity (`applyEntityEffect`).
- **Condições e filtros de alvo (`applyEntityEffect`):**\n  - Executa somente no servidor: `!pTarget.level().isClientSide`.\n  - Se alvo for `Animal` e `animal.getAge() > 0`, define `animal.setAge(0)`.\n  - Se alvo for `AnimalSummon` e `animal.getAge() > 0`, define `animal.setAge(0)`.\n  - Se alvo for `AbstractIllagerServant` e `servant.getBreedCool() > 0`, define `servant.setBreedCool(0)`.\n- **Resultado se condição falhar:** mudanças não aplicadas ao alvo; efeito ainda concede instantaneamente mas sem alterar idade/cra.

## Efeitos primários e secundários

- **Efeito principal:** remove idade de animais e crias de servos ao consumir brew de fertilidade.\n  - Para Animals/AnimalSummons: `setAge(0)` (define idade como 0).\n  - Para AbstractIllagerServant: `setBreedCool(0)` (define tempo de reprodução como 0).\n- **Efeitos secundários:** nenhum efeito além da remoção de idade; o efeito é concedido instantaneamente e pode linger enquanto o brew durar.\n- **Separar solicitação de efeito de efeito realmente aplicado:** solicitação = consumo do brew; efeito aplicado = alteração de idade do animal conforme condições acima.

## Parâmetros e fórmulas exatos

- **ID do efeito:** `fertility` (prefixo de registro `effect.goety.fertility`).
- **Custo de alma (soul cost):** configurado via `BrewConfig.FertilityCost.get()` — valor padrão **25** (range [1, Integer.MAX_VALUE]).
- **Capacidade extra:** não aplicável (construtor sem parâmetros de capacity; valor -1 implícito ou default do BrewEffect).
- **Categoria:** `MobEffectCategory.BENEFICIAL` (benéfico).
- **Cor do efeito:** `5329233` (0x3275FF) — cor RGB aplicada ao ícone/partículas.
- **Duração:** não especificada no bytecode observado; efeitos brew padrão usam duração definida pela bebida/registro.
- **Alcance:** consumo (bebida).
- **Tipo de alvo:** LivingEntity (Animal, AnimalSummon, AbstractIllagerServant — verificações `instanceof`).
- **Dano/tipo de dano:** N/A — não causa dano direto; efeito de remoção de idade.
- **Cooldown:** N/A — não definido.
- **Cargas:** N/A.
- **Limites e unidades:** Nenhum limite adicional; efeito aplica `setAge(0)` ou `setBreedCool(0)` se condições forem atendidas.

## Grafo técnico e consumidores

- **Classe:** `com.Polarice3.Goety.common.effects.brew.FertilityBrewEffect`
- **Superclasse:** `com.Polarice3.Goety.common.effects.brew.BrewEffect`
- **Construtor:** `FertilityBrewEffect()` chama `super("fertility", (Integer)BrewConfig.FertilityCost.get(), MobEffectCategory.BENEFICIAL, 5329233)`.
- **Método principal:** `applyEntityEffect(LivingEntity pTarget, @Nullable Entity pSource, @Nullable Entity pIndirectSource, int pAmplifier)`:\n  - Verifica `!pTarget.level().isClientSide`.\n  - Se `pTarget instanceof Animal` e `animal.getAge() > 0`, define `animal.setAge(0)`.\n  - Se `pTarget instanceof AnimalSummon` e `animal.getAge() > 0`, define `animal.setAge(0)`.\n  - Se `pTarget instanceof AbstractIllagerServant` e `servant.getBreedCool() > 0`, define `servant.setBreedCool(0)`.\n- **Registries/Recursos:** `BrewEffects` registry; `BrewConfig.FertilityCost`; `Items.EGG` como ingrediente catalisador.\n- **Callsites relevantes:** consumo de brew → `FertilityBrewEffectInstance` aplica efeito → `FertilityBrewEffect.applyEntityEffect` → remoção de idade do animal.\n- **Offsets/instruções JVM** (do bytecode do JAR instalado):\n  - Construtor: `aload_0`, `ldc \"fertility\"`, `getstatic BrewConfig.FertilityCost`, `checkcast Integer`, `intValue`, `getstatic MobEffectCategory.BENEFICIAL`, `ldc 5329233`, `invokespecial BrewEffect(...)`, `return`.\n  - `applyEntityEffect`: `aload_1.level().isClientSide`, `ifne` (skip se cliente), `aload_1 instanceof Animal`, `ifne` (define age=0), etc.

## Autoria, estado e persistência

- **Author/Proprietário:** Polarice3 (autor do mod Goety).
- **Owner/Caster:** Não aplica (efeito é auto-aplicado ao consumir brew).
- **Target:** Animal/AnimalSummon/AbstractIllagerServant alvo (servidor).
- **Atribuição de dano/NBT:** nenhum dano direto; apenas modificação de NBT de idade/reprodução (`setAge(0)`, `setBreedCool(0)`).
- **Sincronização de rede:** o efeito é sincronizado como qualquer outro MobEffect; alterações de idade são sincronizadas automaticamente.
- **Reload/descartar:** a remoção de idade é imediata; sem persistência após aplicação.

## Interoperabilidade e design de perks

- **Parâmetros que perks poderiam alterar:** custo de alma (25), idade mínima necessária para efeito, tempo de resfriamento de reprodução.
- **Authority do provider:** Goety é a autoridade sobre quais entidades são afetadas e como a idade é removida.
- **Riscos causalmente observáveis:** perks que alteram IA de animal ou comportamento de reprodução podem entrar em conflito; ponto observável sem homologação de API.
- **Como localizar o ponto no código:** classe `FertilityBrewEffect` no pacote `com.Polarice3.Goety.common.effects.brew`; método `applyEntityEffect` é o entry point observável.

## Validação e pendências

- **Evidências reproduzíveis:**\n  - `Get-FileHash -Algorithm SHA256 \"goety-3.2.3.jar\"` → `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`\n  - `jar tf goety-3.2.3.jar` — confirma presença de `FertilityBrewEffect.class`\n  - `javap -classpath goety-3.2.3.jar -p -s -c com.Polarice3.Goety.common.effects.brew.FertilityBrewEffect` — confere assinaturas e offsets (confirmado: construtor sem parâmetros, isInstantenous `()Z`, canLinger `()Z`, applyEntityEffect `(Lnet/minecraft/world/entity/LivingEntity;Lnet/minecraft/world/entity/Entity;Lnet/minecraft/world/entity/Entity;I)V`)\n  - Fonte: `scratch/goety-decomp/com/Polarice3/Goety/common/effects/brew/FertilityBrewEffect.java`\n- **Testes existentes:** nenhum teste físico (cliente/servidor) executado nesta etapa.\n- **Limites do contrato:** comportamento em diferentes tipos de animal não investigado; interação com perks que alteram IA de reprodução não testada.\n- **Próximos testes necessários:** validação física em ambiente modpack (consumir brew fertility, verificar se animal tem idade removida); teste com diferentes tipos de animais (vacas, porcos, galinhas, etc.).