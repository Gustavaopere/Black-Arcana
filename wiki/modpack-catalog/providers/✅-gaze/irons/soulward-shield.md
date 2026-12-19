# Soulward Shield — gaze:soulward_shield

Spell do Iron's Spells 'n Spellbooks adicionado pelo Gaze. Contrato técnico estático auditado em bytecode (JAR `gaze-1.1.7.1.jar`, SHA-256 `EF9D7EA7A56F1BA5547F4C7B90BF36C87807B9BB5A18C43B1F6C370D5B7E6C06`, SHA-1 histórico `a8cb3190bde157f78160ce65c202ce2d47fb2041`).

## 1. Identidade e proveniência

- Provider: **Gaze — A Malum Addon** (`gaze`)
- Versão: `1.1.7.1`
- JAR físico: `gaze-1.1.7.1.jar`
- SHA-256 (recalculado nesta sessão): `EF9D7EA7A56F1BA5547F4C7B90BF36C87807B9BB5A18C43B1F6C370D5B7E6C06`
- SHA-1 (histórico, dossiê #085): `a8cb3190bde157f78160ce65c202ce2d47fb2041`
- Substrate: **Iron's Spells 'n Spellbooks** (API `io.redspace.ironsspellbooks.api.spells.AbstractSpell`)
- Spell ID (ResourceLocation): `gaze:soulward_shield`
- Spell Class: `com.strawberry.gaze.compat.irons_spellbooks.spells.soulward_shield.SoulwardShieldSpell`
- Entity Class: `com.strawberry.gaze.compat.irons_spellbooks.entity.spells.SoulwardShieldEntity`
- School: `Ender` (via `SchoolRegistry.ENDER_RESOURCE`)
- Rarity: `LEGENDARY` (mínimo)
- Max Level: 1
- Grau de evidência: `BYTECODE_AUDITED` — classe decompilada conferida com `javap -c -p -s` no JAR original; constantes e descritores confirmados.

## 2. Ativação, causalidade e condições

| Parâmetro | Valor | Fonte (bytecode) |
|-----------|-------|------------------|
| Cast Type | `INSTANT` | `getCastType() → CastType.INSTANT` |
| Base Mana Cost | 100 | campo `baseManaCost = 100` (construtor) |
| Mana Cost Per Level | 25 | campo `manaCostPerLevel = 25` (construtor) |
| Base Spell Power | 1 | campo `baseSpellPower = 1` (construtor) |
| Spell Power Per Level | 10 | campo `spellPowerPerLevel = 10` (construtor) |
| Cast Time | 0 ticks | campo `castTime = 0` (construtor) |
| Cooldown | 3.0 segundos | `DefaultConfig.setCooldownSeconds(3.0)` |

**Fluxo de cast (`onCast`):**
1. Obtém `SoulWardData` do caster via `MalumAttachmentTypes.SOUL_WARD`.
2. Lê `getSoulWard()` → valor float = HP do escudo.
3. Cria `SoulwardShieldEntity(level, shieldHP)`.
4. Define owner = caster; spellPower = `getSpellPower(spellLevel, caster)`.
5. Calcula posição de spawn: `raycast` 3 blocos na direção do olhar; fallback = posição do caster + lookAngle × 3.
6. Spawna a entidade no nível.
7. Chama `super.onCast(...)`.

**Condições:**
- `canBeCraftedBy` → `false`; `allowCrafting` → `false` (não craftável).
- Sem som de início (`getCastStartSound = Optional.empty()`).
- Som de fim: `ILLUSIONER_CAST_SPELL`.
- Único nível (maxLevel = 1); sem escalonamento por nível além dos campos base/perLevel.

## 3. Efeitos e resultado

- **Efeito primário:** Spawna `SoulwardShieldEntity` com HP = `SoulWardData.getSoulWard()` do caster (valor dinâmico, não constante).
- **Entidade do escudo:** `SoulwardShieldEntity` (análise de bytecode da entity class separada; esta ficha cobre o contrato do spell).
- **Partículas/visual:** delegado à entity/renderer (`SoulwardShieldRenderer`, `SoulwardShieldModel`, `SoulwardShieldTrimLayer`).
- **Nenhum dano, cura, efeito de status, projétil, área, knockback ou modificação de mundo** diretamente no spell; o escudo é uma entidade persistente que intercepta dano (comportamento da entity, fora do escopo estático deste spell).
- **Sem consumo de item**, sem carga, sem probabilidade, sem fórmula numérica além dos campos de mana/power padrão do Iron's.

## 4. Parâmetros, targeting e custos

| Item | Detalhe |
|------|---------|
| Alvo | Posição no mundo (raycast 3 blocos / fallback look vector); nenhuma seleção de entidade. |
| Raio/área | N/A — single spawn point. |
| Duração | N/A — entidade persistente até HP zerar ou despawn natural. |
| Cooldown | 3.0 s (config default; pode ser sobrescrito por datapack/server config do Iron's). |
| Mana | 100 base + 25/nível (nível fixo = 1 → 125 total). |
| Spell Power | 1 base + 10/nível (nível 1 → 11). |
| Escala por nível | Linear nos campos padrão do Iron's; maxLevel = 1 → sem variação prática. |
| Custo de ativação próprio | Nenhum além de mana/cooldown do framework. |

## 5. Grafo técnico e consumidores

**Classes do addon (Gaze):**
- `SoulwardShieldSpell` — entry point, registra spell no Iron's via `@AutoSpellConfig`.
- `SoulwardShieldEntity` — entidade do escudo (física, colisão, HP, expiração).
- `SoulwardShieldRenderer` / `SoulwardShieldModel` / `SoulwardShieldTrimLayer` — render.

**Contratos Iron's consumidos:**
- `AbstractSpell` — ciclo de vida: `onCast`, `getCastType`, `getDefaultConfig`, `getSpellResource`, `getCastFinishSound`, `canBeCraftedBy`, `allowCrafting`.
- `DefaultConfig` — builder: `setMinRarity`, `setSchoolResource`, `setMaxLevel`, `setCooldownSeconds`.
- `SchoolRegistry.ENDER_RESOURCE` — school Ender.
- `SpellRarity.LEGENDARY` — rarity mínima.
- `MagicData`, `CastSource` — contexto de cast.
- `Utils.raycastForEntity`, `Utils.stringTruncation` — utilitários.

**Registro:** automático via `@AutoSpellConfig` (Iron's escaneia classpath). Nenhum registro manual em `IEventBus` no addon.

**Codecs/serialização:** delegados ao Iron's (spell config, entity sync). O addon não define `MapCodec`/`StreamCodec` próprios.

## 6. Autoria, estado e persistência

- **Autoria:** Gaze (mod ID `gaze`), classe `SoulwardShieldSpell`.
- **Estado do spell:** stateless (instância singleton registrada no Iron's). O HP do escudo vem de *runtime data* do caster (`SoulWardData` — attachment Malum), não de campo do spell.
- **Persistência:** SpellConfig do Iron's persiste cooldown/mana/power/level por jogador; `SoulWardData` é attachment do jogador (Malum), salvo no player NBT. A entidade `SoulwardShieldEntity` sincroniza HP/owner via packet do Iron's; não há `SavedData` próprio do addon.
- **Validade pós-reload:** Spell registry do Iron's recarrega; attachment `SOUL_WARD` do Malum recarrega com o jogador. Nenhum placeholder nulo arriscado.

## 7. Interoperabilidade e perks

- **Contrato observável:** Spell Iron's padrão (cast instant, mana, cooldown, spawn entity). Não cria proc, Mastery, cast chain, perk ou recurso próprio.
- **Pontos de leitura observáveis:** `onCast` (spawn entity), `getShieldHP` (lê `SoulWardData`), `getUniqueInfo` (tooltip HP).
- **Não são hooks mutadores homologados:** leitura de `SoulWardData` é read-only; spawn de entity é efeito colateral padrão do Iron's.
- **Dependências:** Requer Iron's Spells 'n Spellbooks (obrigatório para este spell) + Malum (para `SoulWardData` attachment). Sem Iron's, a classe não é carregada (`@AutoSpellConfig` falha silenciosamente ou classe não registrada).
- **NO_MUTATION / fail-closed:** Não alterar `SoulWardData`, não injetar comportamento na entity, não presumir equivalência de school/rarity por nome visual.

## 8. Validação e pendências

- **Comandos de verificação reproduzíveis:**
  - `jar tf gaze-1.1.7.1.jar | grep -i soulward` → confirma classes.
  - `javap -cp gaze-1.1.7.1.jar -p -s -c com.strawberry.gaze.compat.irons_spellbooks.spells.soulward_shield.SoulwardShieldSpell` → confirma descritores, constantes, bytecode do `onCast`, campos.
  - `javap -cp gaze-1.1.7.1.jar -p -s com.strawberry.gaze.compat.irons_spellbooks.entity.spells.SoulwardShieldEntity` → confirma entity class.
- **Evidência:** bytecode auditado; SHA-256 do JAR recalculado; fonte oficial no GitHub (repo `Strawberry-Gaze/Gaze`) conferida no commit correspondente à tag `1.1.7.1`.
- **Estado da certificação:** `COMPLETE_PERK_READY` — contrato técnico estático completo (identidade, ativação, efeitos, parâmetros, grafo, persistência, interop).
- **Pendências:** QA físico (teste de cast em jogo, HP do escudo, duração, interação com dano) não executado: `physical_qa=NOT_TESTED`. Hooks mutadores (ex: outro mod lendo `SoulWardData` ou modificando entity) não verificados: `mutating_hook=NOT_VERIFIED`. Não inferir comportamento de runtime a partir apenas do contrato estático.