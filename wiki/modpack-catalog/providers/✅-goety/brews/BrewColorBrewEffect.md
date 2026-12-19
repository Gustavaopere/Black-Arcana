# Goety 3.2.3 — `brew_color_brew_effect`

Status: **🟡 EM CATALOGAÇÃO** — contrato técnico estático verificado via bytecode e decompilação; física não testada em jogo.

## Identidade e proveniência

- **Provider:** Goety (mod id `goety`).
- **JAR instalado e auditado:** `goety-3.2.3.jar` (NeoForge/Minecraft 1.21.1); SHA-256 `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`.
- **Identidade de efeito no artefato:** `brew_color` — efeito de brew registrado em `BrewEffects` via construtor `BrewColorEffect(dyeItem)` com ingrediente `DyeItem` (qualquer item `DyeItem`).
- **Tipo:** BrewEffect (efeito de brew/preparação mágica).
- **Posição no inventário:** N/A — efeito de brew ativado por impacto de poção/brew ou consumo de bebida.
- **Aquisição documental:** Registrado em `BrewEffects.java` (linha ~496): `this.register(new BrewColorEffect(dyeItem), dyeItem);` (dentro do loop sobre `BuiltInRegistries.ITEM` para itens `DyeItem`).

## Ativação, causalidade e condições

- **Efeito instantâneo:** `isInstantenous()` retorna `true` (opcode `iconst_1`, `ireturn` — visto em bytecode).
- **Pode persistir (linger):** `canLinger()` retorna `true` (opcode `iconst_1`, `ireturn` — visto em bytecode).
- **Gatilho:** ativação de efeito de brew contra alvo (`applyEntityEffect` não aplicado diretamente; efeito altera cor do ícone/partículas).
- **Condições:** efeito aplicado automaticamente ao registrar com ingrediente `DyeItem`; não tem condições de alvo no método `applyEntityEffect` (sobreescrito para retornar `super.getDescriptionId()`).

## Efeitos primários e secundários

- **Efeito principal:** altera a cor do efeito de brew para a cor do corante usado. O ícone e partículas do efeito exibem a cor do `DyeItem` (RGB do corante).
  - Fórmula da cor: `dyeItem.getDyeColor().getTextColor()` (ex.: vermelho = 16711680, azul = 3355443, verde = 32768, etc.).
- **Efeitos secundários:** nenhum efeito secundário além da mudança de cor; o efeito pode ser usado como base para outras potências em combinação com outros brews.
- **Separar solicitação de efeito de efeito aplicado:** o efeito é concedido automaticamente quando um `DyeItem` é usado como ingrediente em um brew; não há spawn de entidades nem aplicação de status.

## Parâmetros e fórmulas exatos

- **ID do efeito:** `brew_color` (prefixo de registro `effect.goety.brew_color`).
- **Custo de alma (soul cost):** `0` — o efeito não cobra custo de alma direto; o custo é absorvido pelo ingrediente `DyeItem` durante o registro do brew.
- **Capacidade extra:** `-1` — sem capacidade extra; o construtor chama `super(dyeItem.getDescriptionId(), 0, -1, ...)`.
- **Categoria:** `MobEffectCategory.NEUTRAL` (define-se conforme o corante; cores neutras são usadas).
- **Cor do efeito:** variável — determinada por `dyeItem.getDyeColor().getTextColor()` (cor RGB do corante). Exemplo: `16711680` para vermelho (corante de sangue), `3355443` para azul, `32768` para verde.
- **Duração:** não especificada no bytecode observado; efeitos brew padrão usam duração definida pela bebida/registro.
- **Alcance:** toque/consumo (bebida).
- **Tipo de alvo:** N/A — efeito puramente visual de cor.
- **Dano/tipo de dano:** N/A — não causa dano.
- **Cooldown:** N/A — não definido.
- **Cargas:** N/A.

## Grafo técnico e consumidores

- **Classe:** `com.Polarice3.Goety.common.effects.brew.BrewColorEffect`
- **Superclasse:** `com.Polarice3.Goety.common.effects.brew.BrewEffect`
- **Construtor:** `BrewColorEffect(DyeItem dyeItem)` chama `super(dyeItem.getDescriptionId(), 0, -1, MobEffectCategory.NEUTRAL, dyeItem.getDyeColor().getTextColor(), true)`.
- **Método principal:** `getDescriptionId()` retorna `"effect.goety.brew_dye"`.
- **Registries/Recursos:** `BrewEffects` registry (registro de efeitos de brew com ingrediente `DyeItem`); loop sobre `BuiltInRegistries.ITEM` para `DyeItem`.
- **Callsites relevantes:** registro em `BrewEffects.initialize()` ao iterar itens `DyeItem`; cada corante registra seu próprio efeito de cor com seu respectivo ID e cor.
- **Offsets/instruções JVM** (do bytecode do JAR instalado):\n  - Construtor: `aload_0`, `aload_1`, `invokevirtual DyeItem.getDescriptionId()`, `ldc 0`, `ldc -1`, `getstatic MobEffectCategory.NEUTRAL`, `ldc <cor>`, `invokespecial BrewEffect(...)`, `putfield dyeItem`, `return`.

## Autoria, estado e persistência

- **Author/Proprietário:** Polarice3 (autor do mod Goety).
- **Owner/Caster:** Não aplica (efeito é auto-aplicado ao registrar brew com corante).
- **Target:** N/A — efeito visual de cor.
- **Atribuição de dano/NBT:** nenhum dano ou NBT alterado.
- **Sincronização de rede:** o efeito é sincronizado como qualquer outro MobEffect; a cor é parte do estado do efeito.
- **Reload/descartar:** a cor persiste enquanto o efeito durar; ao remover o efeito, a cor original volta.

## Interoperabilidade e design de perks

- **Parâmetros que perks poderiam alterar:** cor do efeito (via troca de corante), possível interação com perks de afinação de magia.
- **Authority do provider:** Goety é a autoridade sobre quais corantes são suportados e como o efeito de cor é aplicado.
- **Riscos causalmente observáveis:** perks que alteram cores de efeitos ou adicionam modificadores visuais podem entrar em conflito; ponto observável sem homologação de API.
- **Como localizar o ponto no código:** classe `BrewColorEffect` no pacote `com.Polarice3.Goety.common.effects.brew`; método `getDescriptionId` é o entry point observável.

## Validação e pendências

- **Evidências reproduzíveis:**
  - `Get-FileHash -Algorithm SHA256 "goety-3.2.3.jar"` → `AAC7AB93F540D0C2994E90ABDDA9DA71C652D110ADAE527BCCFB7EA61142CB79`
  - `jar tf goety-3.2.3.jar` — confirma presença de `BrewColorEffect.class`
  - `javap -classpath goety-3.2.3.jar -p -s -c com.Polarice3.Goety.common.effects.brew.BrewColorEffect` — confere assinaturas e offsets
  - Fonte: `scratch/goety-decomp/com/Polarice3/Goety/common/effects/brew/BrewColorEffect.java`
- **Testes existentes:** nenhum teste físico (cliente/servidor) executado nesta etapa.
- **Limites do contrato:** comportamento de diferentes corantes não investigado; efeito em clientes não-client-side não verificado.
- **Próximos testes necessários:** validação física em ambiente modpack (usar corantes diferentes, verificar mudança de cor do efeito); teste com múltiplos corantes.
