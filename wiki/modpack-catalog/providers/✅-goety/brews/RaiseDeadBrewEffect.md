# Goety 3.2.3 — `raise_dead_block_effect`

Status: **🟡 EM CATALOGAÇÃO** — contrato técnico estático verificado via bytecode e decompilação; física não testada em jogo.

## Identidade e proveniência

- **Provider:** Goety (mod id `goety`).
- **JAR instalado e auditado:** `goety-3.2.3.jar` (NeoForge/Minecraft 1.21.1); SHA-256 `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`.
- **Identidade de efeito no artefato:** `raise_dead` — efeito de bloco registrado em `BrewEffects` via construtor `RaiseDeadBrewEffect(int soulCost, int capacityExtra)` com ingrediente `ModItems.GRAVE_DUST.get()`.
- **Tipo:** BrewEffect de bloco (subclasse direta de `BrewEffect`, pacote `...effects.brew.block`).
- **Posição no inventário:** N/A — efeito de bloco ativado por impacto de brew ou aplicação no caldeirão.
- **Aquisição documental:** `this.register(new RaiseDeadBrewEffect((Integer)BrewConfig.RaiseDeadCost.get(), (Integer)BrewConfig.RaiseDeadCapacity.get()), (Item)ModItems.GRAVE_DUST.get());` — `BrewEffects.java` linha 361.

## Ativação, causalidade e condições

- **Efeito instantâneo:** sobrescreve `isInstantenous()` — retorna `true`.
- **Pode persistir (linger):** sobrescreve `canLinger()` — retorna `true`.
- **Gatilho:** `applyBlockEffect(Level, BlockPos, LivingEntity, int pAmplifier, int pAreaOfEffect)` — aplicado à posição de impacto.
- **Condições e filtros (`applyBlockEffect`):** 
  1. Calcula a vida do sumário: `MobUtil.getSummonLifespan(pLevel) * (pAmplifier + 1)`.
  2. Chama `raiseUndead` (súmarios de origem) e, com probabilidade conforme `pAmplifier`, chama `raiseUndead` em posições calculadas por `BlockFinder.SummonPosition`.
  3. `raiseUndead` cria entidades do tipo `ModEntityType.ZOMBIE_SERVANT` ou `SKELETON_SERVANT` (escolhida aleatória), finaliza o spawn com `RitualRequirements.canSummon` (se falha, não adiciona), define posição, owner e vida limitada (`setLimitedLife`).
- **Resultado se condição falhar:** nenhum sumário criado.

## Efeitos primários e secundários

- **Efeito principal:** cria sumários (zumbis/servos esqueletos) acima da posição de impacto, com vida limitada a `MobUtil.getSummonLifespan(pLevel) * (pAmplifier + 1)`.
- **Efeitos secundários:** sons `ModSounds.NECROMANCER_SUMMON`, spawn de um número extra de sumários (proporcional ao amplificador) em posições ao redor, atribuição de owner ao caster.
- **Área de atuação:** posições da origem e posições adicionais (cálculo com `radius = 4 + pAreaOfEffect`).
- **Tipo de alvo:** sumários (zumbis/servos esqueletos).

## Parâmetros e fórmulas exatos

- **ID do efeito:** `raise_dead`.
- **Custo de alma (soul cost):** configurado via `BrewConfig.RaiseDeadCost.get()` — default **50** (range [1, Integer.MAX_VALUE], `.defineInRange(\"raiseDeadCost\", 50, 1, Integer.MAX_VALUE)`).
- **Capacidade extra:** configurado via `BrewConfig.RaiseDeadCapacity.get()` — default **2** (range [0, Integer.MAX_VALUE], `.defineInRange(\"raiseDeadCapacity\", 2, 0, Integer.MAX_VALUE)`).
- **Categoria:** `MobEffectCategory.BENEFICIAL`.
- **Cor:** `2036769` (0x1F2ED9).
- **Duração:** N/A — efeito de bloco pontual (instantâneo), mas `canLinger()` true.
- **Alcance:** posições da origem e posições adicionais (cálculo com `radius = 4 + pAreaOfEffect`).
- **Tipo de alvo:** sumários (zumbis/servos esqueletos).
- **Dano/tipo de dano:** N/A — nenhum.
- **Cooldown:** N/A.
- **Cargas:** N/A.
- **Limites e unidades:** `pAmplifier` (0–255) multiplica a vida do sumário (`getSummonLifespan * (pAmplifier + 1)`) e controla a chance de spawn de sumários extras (`pAmplifier * 0.5` para h=1, `pAmplifier * 0.25` para h>1); `pAreaOfEffect` afeta o raio dos posicionamentos extras (`4 + pAreaOfEffect`).

## Grafo técnico e consumidores

- **Classe:** `com.Polarice3.Goety.common.effects.brew.block.RaiseDeadBrewEffect`.
- **Superclasse:** `com.Polarice3.Goety.common.effects.brew.BrewEffect` (herda direto).
- **Construtor:** `RaiseDeadBrewEffect(int soulCost, int capacityExtra)` → `super(\"raise_dead\", soulCost, capacityExtra, MobEffectCategory.BENEFICIAL, 2036769)`; descriptor bytecode `(II)V`.
- **Método principal:** `applyBlockEffect(Level, BlockPos, LivingEntity, int, int)`; descriptor bytecode `(Lnet/minecraft/world/level/Level;Lnet/minecraft/core/BlockPos;Lnet/minecraft/world/entity/LivingEntity;II)V` (confirmado via `javap -p -s`).
- **Métodos auxiliares:** `raiseDead` (estático), `raiseUndead` (privado estático).
- **Callsites:** registro em `BrewEffects.initialize()` (linha 361).
- **Consumidor notável:** nenhum consumidor interno adicional encontrado neste recorte.

## Autoria, estado e persistência

- **Author/Proprietário:** Polarice3 (Goety).
- **Owner/Caster:** `pSource` (LivingEntity que aplicou o brew).
- **Target:** sumários (zumbis/servos esqueletos) criados acima da posição de impacto.
- **Atribuição de dano/NBT:** nenhum dano; spawn de entidades; sem NBT próprio.
- **Sincronização de rede:** spawn de entidades no servidor refletido automaticamente no cliente.
- **Reload/descartar:** `canLinger() == true`; entidades têm vida limitada.

## Interoperabilidade e design de perks

- **Parâmetros que perks poderiam alterar:** soul cost/capacidade (via config), amplificador (vida e quantidade de sumários), área (raio dos posicionamentos extras).
- **Authority do provider:** Goety decide custos, categoria e cor; as regras de summon (RitualRequirements, tipos) são do Minecraft/Goety.
- **Riscos causais observáveis:** alterações em `MobUtil.getSummonLifespan`, `BlockFinder.SummonPosition`, `RitualRequirements.canSummon` ou tipos de sumário podem interferir; ponto observável sem homologação de API.
- **Como localizar o ponto no código:** classe `RaiseDeadBrewEffect` em `com.Polarice3.Goety.common.effects.brew.block`; método `applyBlockEffect` é o entry point observável.

## Validação e pendências

- **Evidências reproduzíveis:** 
  - `Get-FileHash -Algorithm SHA256 \"goety-3.2.3.jar\"` → `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`
  - `jar tf goety-3.2.3.jar` — confirma `com/Polarice3/Goety/common/effects/brew/block/RaiseDeadBrewEffect.class`
  - `javap -classpath goety-3.2.3.jar -p -s com.Polarice3.Goety.common.effects.brew.block.RaiseDeadBrewEffect` — construtor `(II)V` e `applyBlockEffect (Lnet/minecraft/world/level/Level;Lnet/minecraft/core/BlockPos;Lnet/minecraft/world/entity/LivingEntity;II)V` confirmados; `isInstantenous()` retorna true; `canLinger()` retorna true.
  - Fonte decompilada: `scratch/goety-decomp/com/Polarice3/Goety/common/effects/brew/block/RaiseDeadBrewEffect.java` (Vineflower, apoio)
- **Testes existentes:** nenhum teste físico (cliente/servidor) executado nesta etapa.
- **Limites do contrato:** default exato de `RaiseDeadCost`/`RaiseDeadCapacity` extraído de `BrewConfig.java` linhas 259-260 e 287-288.
- **Próximos testes necessários:** validação física (impacto de brew com grave dust); verificar spawn de sumários e vida limitada conforme amplificador.