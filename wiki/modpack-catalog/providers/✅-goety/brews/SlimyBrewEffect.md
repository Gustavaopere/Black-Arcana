# Goety 3.2.3 — `slimy_block_effect`

Status: **🟡 EM CATALOGAÇÃO** — contrato técnico estático verificado via bytecode e decompilação; física não testada em jogo.

## Identidade e proveniência

- **Provider:** Goety (mod id `goety`).
- **JAR instalado e auditado:** `goety-3.2.3.jar` (NeoForge/Minecraft 1.21.1); SHA-256 `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`.
- **Identidade de efeito no artefato:** `slimy` — efeito de bloco registrado em `BrewEffects` via construtor `SlimyBrewEffect(int soulCost, int capacityExtra)` com ingrediente `Items.SLIME_BLOCK`.
- **Tipo:** BrewEffect de bloco (subclasse direta de `BrewEffect`, pacote `...effects.brew.block`).
- **Posição no inventário:** N/A — efeito de bloco ativado por impacto de brew ou aplicação no caldeirão.
- **Aquisição documental:** `this.register(new SlimyBrewEffect((Integer)BrewConfig.SlimyCost.get(), (Integer)BrewConfig.SlimyCapacity.get()), Items.SLIME_BLOCK);` — `BrewEffects.java` linha 365.

## Ativação, causalidade e condições

- **Efeito instantâneo:** sobrescreve `isInstantenous()` — retorna `true`.
- **Pode persistir (linger):** sobrescreve `canLinger()` — retorna `true`.
- **Gatilho:** `applyBlockEffect(Level, BlockPos, LivingEntity, int pAmplifier, int pAreaOfEffect)` — aplicado à posição de impacto.
- **Condições e filtros (`applyBlockEffect`):** 
  1. Calcula a vida do servant: `MobUtil.getSummonLifespan(pLevel) * (pAmplifier + 1)`.
  2. Chama `makeSlimes` (slimes) com a vida calculada.
  3. `makeSlimes` cria entidades do tipo `ModEntityType.SLIME_SERVANT`, finaliza o spawn com `RitualRequirements.canSummon` (se falha, não adiciona), define posição (`upFromBottomCenterOf`), atribui owner e define tamanho e vida limitada.
  4. Toca som `ModSounds.NECROMANCER_SUMMON`.
- **Resultado se condição falhar:** nenhum servant criado.

## Efeitos primários e secundários

- **Efeito principal:** cria servants de slime acima da posição de impacto, com vida limitada a `MobUtil.getSummonLifespan(pLevel) * (pAmplifier + 1)`.
- **Efeitos secundários:** som `ModSounds.NECROMANCER_SUMMON`, spawn de 1 + pAmplifier servents em posições aleatórias ao redor, atribuição de owner ao caster, definição de tamanho (1) e vida limitada.
- **Área de atuação:** posição acima da origem e posições ao redor (cálculo com `radius = 4 + pAreaOfEffect`).
- **Tipo de alvo:** servants de slime.

## Parâmetros e fórmulas exatos

- **ID do efeito:** `slimy`.
- **Custo de alma (soul cost):** configurado via `BrewConfig.SlimyCost.get()` — default **50** (range [1, Integer.MAX_VALUE], `.defineInRange(\"slimyCost\", 50, 1, Integer.MAX_VALUE)`).
- **Capacidade extra:** configurado via `BrewConfig.SlimyCapacity.get()` — default **2** (range [0, Integer.MAX_VALUE], `.defineInRange(\"slimyCapacity\", 2, 0, Integer.MAX_VALUE)`).
- **Categoria:** `MobEffectCategory.BENEFICIAL`.
- **Cor:** `7715172` (0x75D23C).
- **Duração:** N/A — efeito de bloco pontual (instantâneo), mas `canLinger()` true.
- **Alcance:** posição acima da origem e posições ao redor (cálculo com `radius = 4 + pAreaOfEffect`).
- **Tipo de alvo:** servants de slime.
- **Dano/tipo de dano:** N/A — nenhum.
- **Cooldown:** N/A.
- **Cargas:** N/A.
- **Limites e unidades:** `pAmplifier` (0–255) multiplica a vida do servant (`getSummonLifespan * (pAmplifier + 1)`) e controla o número de servants spawnados (`1 + pAmplifier`); `pAreaOfEffect` afeta o raio dos posicionamentos extras (`4 + pAreaOfEffect`).

## Grafo técnico e consumidores

- **Classe:** `com.Polarice3.Goety.common.effects.brew.block.SlimyBrewEffect`.
- **Superclasse:** `com.Polarice3.Goety.common.effects.brew.BrewEffect` (herda direto).
- **Construtor:** `SlimyBrewEffect(int soulCost, int capacityExtra)` → `super(\"slimy\", soulCost, capacityExtra, MobEffectCategory.BENEFICIAL, 7715172)`; descriptor bytecode `(II)V`.
- **Método principal:** `applyBlockEffect(Level, BlockPos, LivingEntity, int, int)`; descriptor bytecode `(Lnet/minecraft/world/level/Level;Lnet/minecraft/core/BlockPos;Lnet/minecraft/world/entity/LivingEntity;II)V` (confirmado via `javap -p -s`).
- **Métodos auxiliares:** `makeSlimes` (estático), `makeSlimes` privado estático, `setSize`, `setPersistenceRequired`, `setLimitedLife`.
- **Callsites:** registro em `BrewEffects.initialize()` (linha 365).
- **Consumidor notável:** nenhum consumidor interno adicional encontrado neste recorte.

## Autoria, estado e persistência

- **Author/Proprietário:** Polarice3 (Goety).
- **Owner/Caster:** `pSource` (LivingEntity que aplicou o brew).
- **Target:** servants de slime criados acima da posição de impacto.
- **Atribuição de dano/NBT:** nenhum dano; spawn de entidades; sem NBT próprio.
- **Sincronização de rede:** spawn de entidades no servidor refletido automaticamente no cliente.
- **Reload/descartar:** `canLinger() == true`; entidades têm vida limitada.

## Interoperabilidade e design de perks

- **Parâmetros que perks poderiam alterar:** soul cost/capacidade (via config), amplificador (vida e quantidade de servants), área (raio dos posicionamentos extras).
- **Authority do provider:** Goety decide custos, categoria e cor; as regras de summon (RitualRequirements, tipos) são do Minecraft/Goety.
- **Riscos causais observáveis:** alterações em `MobUtil.getSummonLifespan`, `BlockFinder.SummonPosition`, `RitualRequirements.canSummon` ou tipos de servant podem interferir; ponto observável sem homologação de API.
- **Como localizar o ponto no código:** classe `SlimyBrewEffect` em `com.Polarice3.Goety.common.effects.brew.block`; método `applyBlockEffect` é o entry point observável.

## Validação e pendências

- **Evidências reproduzíveis:** 
  - `Get-FileHash -Algorithm SHA256 \"goety-3.2.3.jar\"` → `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`
  - `jar tf goety-3.2.3.jar` — confirma `com/Polarice3/Goety/common/effects/brew/block/SlimyBrewEffect.class`
  - `javap -classpath goety-3.2.3.jar -p -s com.Polarice3.Goety.common.effects.brew.block.SlimyBrewEffect` — construtor `(II)V` e `applyBlockEffect (Lnet/minecraft/world/level/Level;Lnet/minecraft/core/BlockPos;Lnet/minecraft/world/entity/LivingEntity;II)V` confirmados; `isInstantenous()` retorna true; `canLinger()` retorna true.
  - Fonte decompilada: `scratch/goety-decomp/com/Polarice3/Goety/common/effects/brew/block/SlimyBrewEffect.java` (Vineflower, apoio)
- **Testes existentes:** nenhum teste físico (cliente/servidor) executado nesta etapa.
- **Limites do contrato:** default exato de `SlimyCost`/`SlimyCapacity` extraído de `BrewConfig.java` linhas 262-263 e 289-290.
- **Próximos testes necessários:** validação física (impacto de brew com slime block); verificar spawn de servants e vida limitada conforme amplificador.