# Goety 3.2.3 — `potion_brew_effect`

Status: **🟡 EM CATALOGAÇÃO** — contrato técnico estático verificado via bytecode e decompilação; física não testada em jogo.

## Identidade e proveniência

- **Provider:** Goety (mod id `goety`).
- **JAR instalado e auditado:** `goety-3.2.3.jar` (NeoForge/Minecraft 1.21.1); SHA-256 `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`.
- **Identidade de efeito no artefato:** `potion` — efeito de brew delegado ao subjacente `MobEffect`, registrado em `BrewEffects` com construtores `PotionBrewEffect(MobEffect, int, int, int)` usando ingredientes variados (items como `Items.OCCULT_FABRIC`, `Items.SHULKER_BOX`, `Items.ENDER_PEARL`, etc.).
- **Tipo:** BrewEffect (efeito de brew/preparação mágica).
- **Posição no inventário:** N/A — efeito de brew ativado por consumo da bebida.
- **Aquisição documental:** Registrado em `BrewEffects.java` (linhas ~350~ a ~580): múltiplos `this.register(new PotionBrewEffect(...), <item>)` dentro do método `initialize()`; cada registro usa um `GoetyEffect` específico e seus respectivos `BrewConfig.<Effect>Cost/Capture`.

## Ativação, causalidade e condições

- **Efeito instantâneo:** delegado ao `mobEffect.isInstantenous()` — retorno depende da implementação do `MobEffect` subjacente (ex.: Cursed é instantâneo, Regeneration não é).
- **Pode persistir (linger):** delegado ao `true` fixo no canLinger (note: a classe sobrescreve `canLinger()` para retornar `true` independente do efeito interno).
- **Gatilho:** ativação de efeito de brew contra LivingEntity (`applyEntityEffect` / `applyInstantenousEffect`).
- **Condições e filtros de alvo:** delegado ao efeito interno `mobEffect`; não há condições adicionais específicas do PotionBrewEffect além do mecanismo do efeito subjacente.
- **Resultado se condição falhar:** dependente do efeito interno.

## Efeitos primários e secundários

- **Efeito principal:** delegado ao `mobEffect` subjacente (aplicação de ticks de efeito, efeitos instantâneos, etc.).
  - Exemplo: `CursedBrewEffect` — aplica o efeito Cursed (redução de vida, etc.).
  - Exemplo: `MovementSpeedBrewEffect` — aplica Movimento Acelerado.
  - Cada GoetyEffect tem seu próprio comportamento documentado separadamente.
- **Efeitos secundários:** delegado ao efeito interno `mobEffect`; pode incluir partículas, sons, alterações de atributos, etc. conforme a implementação do MobEffect.
- **Separar solicitação de efeito de efeito realmente aplicado:** solicitação = consumo do brew; efeito aplicado = mecanismo completo do `mobEffect` subjacente (ticks, instantâneo, linger).

## Parâmetros e fórmulas exatos

O `PotionBrewEffect` não define custos/parâmetros fixos por si mesmo; cada instância usa valores configurados via `BrewConfig`:

- **Custo de alma (soul cost):** configurado via `BrewConfig.<Efeito>Cost.get()` — valor varia por efeito (ex.: `CursedCost` default 100, `BlindnessCost` default 100, etc.). O construtor `PotionBrewEffect(MobEffect, int soulCost, int cap, int duration)` recebe esses valores como argumentos.
- **Capacidade extra:** configurada via `BrewConfig.<Efeito>Capacity.get()` — valor varia por efeito (ex.: `CursedCapacity` default 250, `BlindnessCapacity` default 1800, etc.).
- **Duração:** configurada via método `effect.getCategory()` e argumentos passados ao construtor (ex.: duração 600 ticks para muitos efeitos, 1800 para outros, 1 para efeitos de cura).
- **Categoria:** `effect.getCategory()` — varia conforme o `MobEffect` subjacente (BENEFICIAL, HARMFUL, NEUTRAL).
- **Cor do efeito:** `effect.getColor()` — varia conforme o `MobEffect` subjacente.
- **Duração do efeito no mundo:** definida pelo quarto argumento do construtor (ex.: `600`, `1800`, `1`, `900`, `3600` ticks).
- **Alcance:** consumo (bebida).
- **Tipo de alvo:** LivingEntity (afetado pelo `mobEffect` subjacente).
- **Dano/tipo de dano:** variável — conforme o `mobEffect` subjacente (ex.: DAMAGE para efeitos de dano, HEAL para cura).
- **Cooldown:** variável — conforme o `mobEffect` subjacente.
- **Cargas:** variável — conforme o `mobEffect` subjacente.
- **Limites e unidades:** depende da implementação do `MobEffect` específico.

## Grafo técnico e consumidores

- **Classe:** `com.Polarice3.Goety.common.effects.brew.PotionBrewEffect`
- **Superclasse:** `com.Polarice3.Goety.common.effects.brew.BrewEffect`
- **Construtores principais:**
  1. `PotionBrewEffect(Holder<MobEffect> effect, int soulCost, int cap, int duration)` — registra com Holder e custos explícitos.
  2. `PotionBrewEffect(MobEffect effect, int soulCost, int cap, int duration)` — registra com MobEffect valor, custos e duração.
  3. Outros overloads com ou sem Holder, variando os argumentos de cost, cap, duration.
- **Método principal:**
  - `applyEffectTick(LivingEntity p_19467_, int p_19468_)` → chama `this.mobEffect.applyEffectTick(p_19467_, p_19468_)`.
  - `applyInstantenousEffect(...)` → chama `this.mobEffect.applyInstantenousEffect(...)`.
  - `isInstantenous()` → retorna `this.mobEffect.isInstantenous()`.
  - `canLinger()` → retorna `true` (fixo).
  - `getOrCreateDescriptionId()` → retorna `this.mobEffect.getDescriptionId()`.
- **Registries/Recursos:** `BrewEffects` registry; `BrewConfig.<Efeito>Cost`, `BrewConfig.<Efeito>Capacity`; `Items.<ingrediente>`; `GoetyEffects.<Efeito>` (ex.: Cursed, Deflective, Ender_Ground, Evil_Eye, Explosive).
- **Callsites relevantes:** consumo de brew → `PotionBrewEffectInstance` aplica efeito → delega a `mobEffect` (ex.: `GoetyEffects.CURSED`).
- **Offsets/instruções JVM** (do bytecode do JAR instalado): depende do efeito específico instanciado; ponto de entrada observável é o método `getOrCreateDescriptionId` e os overloads de construtor.

## Autoria, estado e persistência

- **Author/Proprietário:** Polarice3 (autor do mod Goety).
- **Owner/Caster:** Não aplica (efeito é auto-aplicado ao consumir brew; a instância do efeito é delegada).
- **Target:** LivingEntity alvo (afetado pelo `mobEffect` subjacente).
- **Atribuição de dano/NBT:** variável — conforme o `mobEffect` subjacente.
- **Sincronização de rede:** o efeito é sincronizado como qualquer outro MobEffect; o `mobEffect` subjacente determina o estado de sincronização.
- **Reload/descartar:** a instância do efeito persiste enquanto o brew durar; ao remover, o efeito interno é removido.

## Interoperabilidade e design de perks

- **Parâmetros que perks poderiam alterar:** custo de alma (configurado em BrewConfig), duração do efeito, escolha do efeito interno (qual GoetyEffect ou MobEffect usar), cor e categoria.
- **Authority do provider:** Goety é a autoridade sobre quais efeitos internos são suportados e como os custos/durações são configurados.
- **Riscos causalmente observáveis:** perks que alteram efeitos de MobEffect ou substituírem o efeito interno podem entrar em conflito; ponto observável sem homologação de API.
- **Como localizar o ponto no código:** classe `PotionBrewEffect` no pacote `com.Polarice3.Goety.common.effects.brew`; métodos `isInstantenous()`, `canLinger()`, `applyEffectTick` são entry points observáveis.

## Validação e pendências

- **Evidências reproduzíveis:**\n  - `Get-FileHash -Algorithm SHA256 \"goety-3.2.3.jar\"` → `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`\n  - `jar tf goety-3.2.3.jar` — confirma presença de `PotionBrewEffect.class`\n  - `javap -classpath goety-3.2.3.jar -p -s -c com.Polarice3.Goety.common.effects.brew.PotionBrewEffect` — confere assinaturas e overloads de construtor (confirmado: 6 construtores com variações de Holder/MobEffect, soulCost, cap, duration)\n  - Fonte: `scratch/goety-decomp/com/Polarice3/Goety/common/effects/brew/PotionBrewEffect.java`\n  - Registro em `BrewEffects.java` confere: cada `this.register(new PotionBrewEffect(...), <item>)` usa custo/capacidade/duração configurados em `BrewConfig`.\n- **Testes existentes:** nenhum teste físico (cliente/servidor) executado nesta etapa.\n- **Limites do contrato:** comportamento depende do `mobEffect` subjacente; inventário completo de efeitos Goety+PotionBrewEffect não mapeado completamente; interação com perks que substituírem o efeito interno não testada.\n- **Próximos testes necessários:** validação física em ambiente modpack (consumir brew com efeito específico, conferir ticks, cor, duração); teste com diferentes efeitos internos (Cursed, Deflective, etc.).