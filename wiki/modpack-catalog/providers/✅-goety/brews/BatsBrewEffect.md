# Goety 3.2.3 — `bats_brew_effect`

Status: **🟡 EM CATALOGAÇÃO** — contrato técnico estático verificado via bytecode e decompilação; física não testada em jogo.

## Identidade e proveniência

- **Provider:** Goety (mod id `goety`).
- **JAR instalado e auditado:** `goety-3.2.3.jar` (NeoForge/Minecraft 1.21.1); SHA-256 `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`.
- **Identidade de efeito no artefato:** `bats` — efeito de brew registrado em `BrewEffects` via construtor `BatsBrewEffect(int soulCost, int capacityExtra)` com ingrediente `Items.BEETROOT_SOUP`.
- **Tipo:** BrewEffect (efeito prejudicial de arremesso/consumo de poção).
- **Posição no inventário:** N/A — efeito de brew ativado por impacto de poção de arremesso ou consumo de bebida.
- **Aquisição documental:** Registrado em `BrewEffects.java` (linha 313): `this.register(new BatsBrewEffect((Integer)BrewConfig.BatBurstCost.get(), (Integer)BrewConfig.BatBurstCapacity.get()), Items.BEETROOT_SOUP);`.

## Ativação, causalidade e condições

- **Efeito instantâneo:** `isInstantenous()` retorna `true` (bytecode `iconst_1; ireturn`).
- **Pode persistir (linger):** `canLinger()` retorna `true` (bytecode `iconst_1; ireturn`).
- **Gatilho:** ativação de efeito de poção/brew contra LivingEntity (`applyEntityEffect`).
- **Condições e filtros (`applyEntityEffect`):**
  - Alvo não pode ser abelha: `!(pTarget instanceof Bee)`.
  - Alvo não pode ser morcego: `!(pTarget instanceof Bat)`.
  - Alvo não nulo: `pTarget != null`.
  - Alvo não é a fonte indireta: `pTarget != pIndirectSource`.
  - Alvo elegível conforme seletor: `EntitySelector.NO_CREATIVE_OR_SPECTATOR.test(pTarget)` (ignora jogadores em modo criativo ou espectador).
- **Resultado se condição falhar:** retorna imediatamente sem spawnar entidades (opcode `ifne`/`ifeq` para offset 158 `return`).

## Efeitos primários e secundários

- **Efeito principal:** invoca uma horda de VampireBats hostis ao redor do alvo.
  - Quantidade de morcegos: `int amount = pTarget.level().random.nextInt(pAmplifier + 2) + 3;`
    - Com Amplifier 0: intervalo de 3 a 4 morcegos (`nextInt(2) + 3`).
    - Com Amplifier N: intervalo de 3 a N + 4 morcegos (`nextInt(N + 2) + 3`).
  - Cada VampireBat instanciado como `new VampireBat(ModEntityType.VAMPIRE_BAT.get(), pTarget.level())`.
  - Posicionado ao redor do alvo: `bat.moveTo(BlockFinder.SummonRadius(pTarget.blockPosition(), bat, pTarget.level()), 0.0F, 0.0F)`.
  - Atribuição de dono: se `pIndirectSource instanceof LivingEntity livingEntity`, executa `bat.setTrueOwner(livingEntity)`.
  - Alvo de ataque imediato: `bat.setTarget(pTarget)`.
  - Tag de conjuração adicionada: `bat.addTag(ConstantPaths.conjuredBat())`.
  - Entidade adicionada ao nível: `pTarget.level().addFreshEntity(bat)`.
- **Efeitos secundários:** os `VampireBat` atacam o alvo de forma autônoma de acordo com suas metas de IA padrão.
- **Separar solicitação de efeito de efeito aplicado:** a poção atinge o alvo (solicitação); se o alvo não for espectador/criativo/morcego/abelha nem o próprio conjurador, os morcegos são efetivamente spawnados e agregados à lista de entidades do mundo (aplicado).

## Parâmetros e fórmulas exatos

- **ID do efeito:** `bats` (prefixo de registro `effect.goety.bats`).
- **Custo de alma (soul cost):** configurado via `BrewConfig.BatBurstCost.get()` — default **100** (range [1, Integer.MAX_VALUE], `.defineInRange("batBurstCost", 100, 1, Integer.MAX_VALUE)`).
- **Capacidade extra:** configurado via `BrewConfig.BatBurstCapacity.get()` — default **2** (range [0, Integer.MAX_VALUE], `.defineInRange("batBurstCapacity", 2, 0, Integer.MAX_VALUE)`).
- **Categoria:** `MobEffectCategory.HARMFUL` (prejudicial).
- **Cor:** `5390368` (hex `0x524020`) — RGB aplicada ao ícone/partículas.
- **Ingrediente catalisador da receita:** `Items.BEETROOT_SOUP` (sopa de beterraba).
- **Quantidade gerada:** `random.nextInt(pAmplifier + 2) + 3` morcegos.
- **Dano/Tipo de dano:** dano não é direto pelo brew; o dano é causado subsequentemente pelos ataques físicos do `VampireBat`.
- **Duração:** efeito instantâneo com suporte a poções de área persistente (`canLinger = true`).
- **Alcance:** impacto/poção de arremesso ou consumo de bebida.
- **Target:** `pTarget` (alvo), não `pIndirectSource` (não ataca o arremessador).

## Grafo técnico e consumidores

- **Classe:** `com.Polarice3.Goety.common.effects.brew.BatsBrewEffect`
- **Superclasse:** `com.Polarice3.Goety.common.effects.brew.BrewEffect`
- **Entidades envolvidas:**
  - `com.Polarice3.Goety.common.entities.ModEntityType.VAMPIRE_BAT`
  - `com.Polarice3.Goety.common.entities.neutral.VampireBat`
- **Utilitários chamados:**
  - `com.Polarice3.Goety.utils.BlockFinder.SummonRadius(BlockPos, Entity, Level)`
  - `com.Polarice3.Goety.utils.ConstantPaths.conjuredBat()`
- **Consumidores do efeito:**
  - `BrewEffects.java`: registro global de brews para caldeirão e brewing do Goety.
  - `Crone` (Crone) utiliza `new BatsBrewEffect(0, 0)` como projétil de feitiçaria lançado por bruxas de elite.
- **Hashes e Bytecode:**
  - JAR: `goety-3.2.3.jar` SHA-256 `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`.
  - Descriptor de construtor: `(II)V`.
  - Descriptor de `applyEntityEffect`: `(LivingEntity;Lnet/minecraft/world/entity/Entity;Lnet/minecraft/world/entity/Entity;I)V`.
- **Testes físicos em jogo:** pendente validação em runtime do modpack com caldeirão e arremesso real.

## Autoria, estado e persistência

- **Autor/Proprietário:** Polarice3 (Goety).
- **Caster/Owner:** `pIndirectSource` se for `LivingEntity` torna-se `trueOwner` do `VampireBat` invocado.
- **Target:** `pTarget` torna-se a meta imediata (`setTarget`) dos morcegos.
- **Persistência das entidades:** entidades recebem tag de conjuração (`ConstantPaths.conjuredBat()`), sujeitas à mecânica de despawn de conjurados de Goety quando sem dono ou após expirar tempo de vida.
- **Sincronização de rede:** os morcegos são entidades mundiais completas sincronizadas automaticamente via packets de spawn de entidade do NeoForge.

## Interoperabilidade e design de perks

- **Parâmetros modificáveis por perks:** custo de alma base (100 via config), capacidade extra (2 via config), escala de morcegos via nível de amplificador do efeito de poção.
- **Pontos de extensão para RPG Skill Tree / Black Arcana:**
  - Hooks em `applyEntityEffect` para amplificar `amount` ou aplicar efeitos adicionais aos morcegos invocados (ex: buffs de vampirismo, veneno).
  - Perks de afinidade necromântica/vampírica podem reagir à tag `ConstantPaths.conjuredBat()`.
- **Riscos e limites de segurança:**
  - Amplifiers muito altos podem gerar sobrecarga de entidades (ex: amplifier 100 geraria dezenas de morcegos). Recomendado capping defensivo.
  - Não atinge o próprio conjurador (`pTarget != pIndirectSource`), mas atinge aliados se não houver time/party configurado.
- **Clean-room / No mutation:** Nenhuma alteração direta no bytecode ou injeção mutadora nesta etapa de catalogação.

## Validação e pendências

- **Evidências reproduzíveis:**
  - `javap -classpath goety-3.2.3.jar -p -s -c com.Polarice3.Goety.common.effects.brew.BatsBrewEffect` — construtor `(II)V`, `isInstantenous() ()Z`, `canLinger() ()Z`, `applyEntityEffect (...)V`.
  - Decompilação inspecionada em `scratch/goety-decomp/com/Polarice3/Goety/common/effects/brew/BatsBrewEffect.java` (linhas 16–52).
  - Definições de config em `scratch/goety-decomp/com/Polarice3/Goety/config/BrewConfig.java` (`BatBurstCost`, `BatBurstCapacity`).
  - Registro em `scratch/goety-decomp/com/Polarice3/Goety/common/effects/brew/BrewEffects.java` (linha 313).
- **Testes existentes:** pendente validação em runtime do modpack com caldeirão e arremesso real.
