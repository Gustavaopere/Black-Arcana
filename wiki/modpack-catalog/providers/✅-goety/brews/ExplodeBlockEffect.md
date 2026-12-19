# Goety 3.2.3 — `explode_block_effect`

Status: **🟡 EM CATALOGAÇÃO** — contrato técnico estático verificado via bytecode e decompilação; física não testada em jogo.

## Identidade e proveniência

- **Provider:** Goety (mod id `goety`).
- **JAR instalado e auditado:** `goety-3.2.3.jar` (NeoForge/Minecraft 1.21.1); SHA-256 `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`.
- **Identidade de efeito no artefato:** `explode` — efeito de bloco registrado em `BrewEffects` via construtor `ExplodeBlockEffect(int soulCost, int capacityExtra)` com ingrediente `Items.TNT`.
- **Tipo:** BrewEffect de bloco (subclasse direta de `BrewEffect`, pacote `...effects.brew.block`).
- **Posição no inventário:** N/A — efeito de bloco ativado por impacto de brew ou aplicação no caldeirão.
- **Aquisição documental:** `this.register(new ExplodeBlockEffect((Integer)BrewConfig.ExplodeCost.get(), (Integer)BrewConfig.ExplodeCapacity.get()), Items.TNT);` — `BrewEffects.java` linha 320.

## Ativação, causalidade e condições

- **Efeito instantâneo:** não sobrescreve `isInstantenous()` — herda o default `false` da superclasse `BrewEffect` (verificado em `BrewEffect.java` linhas 89–91 e bytecode `iconst_0; ireturn`).
- **Pode persistir (linger):** não sobrescreve `canLinger()` — herda o default `false` da superclasse `BrewEffect` (linhas 93–95).
- **Gatilho:** `applyBlockEffect(Level, BlockPos, LivingEntity, int pAmplifier, int pAreaOfEffect)` — aplicado à posição de impacto.
- **Condições e filtros:** nenhuma condição além do entry point; o método apenas chama `pLevel.explode(...)`.
- **Resultado se condição falhar:** nenhum efeito de explosão.

## Efeitos primários e secundários

- **Efeito principal:** dispara explosão na posição acima do impacto (Y+1) com interação `BLOCK`, potência `pAreaOfEffect + pAmplifier / 2.0F + 2.0F`.
  - Área: potência `pAreaOfEffect + floor(pAmplifier/2) + 2`.
- **Efeitos secundários:** nenhum no bloco; explosão é feita pela engine (`Level.explode`).

## Parâmetros e fórmulas exatos

- **ID do efeito:** `explode` (prefixo de registro `effect.goety.explode`).
- **Custo de alma (soul cost):** configurado via `BrewConfig.ExplodeCost.get()`.
- **Capacidade extra:** configurado via `BrewConfig.ExplodeCapacity.get()` (construtor com `cap`).
- **Categoria:** `MobEffectCategory.HARMFUL`.
- **Cor:** `14364442` (0xD8B6D6, roxo).
- **Alcance:** potência `pAreaOfEffect + (pAmplifier / 2) + 2`.
- **Tipo de alvo:** bloco de explosão na posição de impacto (Y+1); blocos dentro da esfera da explosão são afetados pela explosão de interação `BLOCK`.
- **Dano/tipo de dano:** N/A no método de bloco; exploração da engine.
- **Cooldown:** N/A.
- **Cargas:** N/A.
- **Limites e unidades:** `pAmplifier` (0–255) controla parcial do cálculo da potência (`pAmplifier / 2` truncado).

## Grafo técnico e consumidores

- **Classe:** `com.Polarice3.Goety.common.effects.brew.block.ExplodeBlockEffect`.
- **Superclasse:** `com.Polarice3.Goety.common.effects.brew.BrewEffect` (herda direto).
- **Construtor:** `ExplodeBlockEffect(int soulCost, int capacityExtra)` → `super("explode", soulCost, capacityExtra, MobEffectCategory.HARMFUL, 14364442)`; descriptor bytecode `(II)V`.
- **Método principal:** `applyBlockEffect(Level, BlockPos, LivingEntity, int, int)`; descriptor bytecode `(Lnet/minecraft/world/level/Level;Lnet/minecraft/core/BlockPos;Lnet/minecraft/world/entity/LivingEntity;II)V` (confirmado via `javap -p -s`).
- **Callsites:** registro em `BrewEffects.initialize()` (linha 320); runtime de brew do Goety chama `applyBlockEffect` no impacto (cadeia `BrewEffectInstance`/caldeirão — fora do recorte).
- **Consumidor notável:** nenhum consumidor interno adicional encontrado neste recorte (busca por `ExplodeBlockEffect` limitada ao registro).

## Autoria, estado e persistência

- **Author/Proprietário:** Polarice3 (Goety).
- **Owner/Caster:** `pSource` (LivingEntity que aplicou o brew) — passa como origem da explosão (`pLevel.explode(pSource, ...)`).
- **Target:** bloco acima do impacto (posição de explosão); blocos na área da explosão.
- **Atribuição de dano/NBT:** N/A no ponto de Goety.
- **Sincronização de rede:** explosão da engine; blocos são atualizados automaticamente pelo cliente.
- **Reload/descartar:** efeito aplicado pontualmente no servidor; não persiste.

## Interoperabilidade e design de perks

- **Parâmetros que perks poderiam alterar:** soul cost/capacity (via config), potência da explosão (pAreaOfEffect, pAmplifier), altura da posição de explosão (Y+1).
- **Authority do provider:** Goety decide a posição da explosão e a potência; a exploração é feita pela engine.
- **Riscos causalmente observáveis:** perks que alteram pAreaOfEffect/pAmplifier mudam a potência; ponto observável sem homologação de API.
- **Como localizar o ponto no código:** classe `ExplodeBlockEffect` em `com.Polarice3.Goety.common.effects.brew.block`; método `applyBlockEffect` é o entry point observável.

## Validação e pendências

- **Evidências reproduzíveis:** 
  - `Get-FileHash -Algorithm SHA256 "goety-3.2.3.jar"` → `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`
  - `jar tf goety-3.2.3.jar` — confirma `com/Polarice3/Goety/common/effects/brew/block/ExplodeBlockEffect.class`
  - `javap -classpath goety-3.2.3.jar -p -s com.Polarice3.Goety.common.effects.brew.block.ExplodeBlockEffect` — construtor `(II)V` e `applyBlockEffect (Lnet/minecraft/world/level/Level;Lnet/minecraft/core/BlockPos;Lnet/minecraft/world/entity/LivingEntity;II)V` confirmados; sem overrides de `isInstantenous`/`canLinger`
  - Fonte decompilada: `scratch/goety-decomp/com/Polarice3/Goety/common/effects/brew/block/ExplodeBlockEffect.java` (Vineflower, apoio)
  - Default `isInstantenous=false`/`canLinger=false`: `scratch/goety-decomp/com/Polarice3/Goety/common/effects/brew/BrewEffect.java` linhas 89–95 + `javap -p -s -c com.Polarice3.Goety.common.effects.brew.BrewEffect`
- **Testes existentes:** nenhum teste físico (cliente/servidor) executado nesta etapa.
- **Limites do contrato:** default exato de `ExplodeCost`/`ExplodeCapacity` não extraídos; exploração da engine (`Level.explode`) fora do recorte.
- **Próximos testes necessários:** validação física (impacto de brew com TNT; verificar potência da explosão por amplificadores 0, 1, 2, 3).