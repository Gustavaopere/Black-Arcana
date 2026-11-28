# Field Overseer

**Estado do contrato:** ✅ `COMPLETE_PERK_READY` — `STATIC_TECHNICAL_CATALOG_ONLY` · `SHA_EXACT_BINARY_BEHAVIOR` · `mutating_hook=NOT_VERIFIED` · `mutation=NO_MUTATION` · `physical_qa=NOT_TESTED` · `perk_certification=NOT_CERTIFIED`.

> O ✅ cobre exclusivamente a documentação estática SHA-exata deste objeto. Não homologa hook mutador, execução no pack, configuração efetiva, universo integral do provider nem QA físico.

## 1. Identidade e proveniência

| Campo | Valor verificado |
|---|---|
| Provider | Apprentice's Codex |
| Mod ID | `apprenticecodex` |
| Registry ID | `apprenticecodex:field_overseer` |
| Host | Iron's Spells 'n Spellbooks (`AbstractSpell`) |
| Interfaces | `IClientBlockTargetingSpell`; `IClientBlockTargetCaptureSpell`; `IClientPlacementPreviewSpell`; `FieldOverseerCastData` pertence à raiz |
| Escola | `SchoolRegistry.LIGHTNING_RESOURCE` (Lightning) |
| Raridade mínima declarada | `UNCOMMON` |
| Níveis declarados | 1–5 (`setMaxLevel(5)`) |
| Tipo de cast | `LONG` |
| Cooldown declarado | `30.0 s` |
| Recurso | Mana do Iron's (`baseManaCost=50`, `manaCostPerLevel=20`) |
| JAR exato | `apprentice_codex-1.0.1.1-mc1.21.1.jar` |
| SHA-256 do JAR | `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86` |
| SHA-1 do JAR | `A3F9C73EBD77D15B7E77AE14F4D0F695FEC3B7CF` |
| Ambiente | Minecraft 1.21.1 · NeoForge · Java 21 |
| Classe de implementação | `jp.aquafactory.apprenticecodex.spell.fieldoverseer.FieldOverseer` |
| Auxiliares da mesma raiz | `FieldOverseerCastData`, `FieldOverseerStaffEntity`, `FieldOverseerManager`, `FieldOverseerEvents`, `FieldOverseerJadeProvider`, `FieldOverseerRangeRenderEvent`, `PlacementHelper`, `EntityRegistry.FIELD_OVERSEER_STAFF`, `DamageTypes.FIELD_OVERSEER` |
| Evidência compartilhada | [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md) |

As versões 0.9.7.1 e 1.0.1 permanecem como histórico; nenhum valor foi reaproveitado sem confirmação no artefato físico 1.0.1.1. Coeficientes/defaults lidos no JAR não são os valores efetivos instalados: mana, cooldown, spell power, nível, raridade e multiplicadores do host permanecem `NÃO VERIFICADOS`. Para chaves de `DamageMultiplierKey`, o `DamageMultiplierServerConfig` declara default `1.0` e faixa `[0.1,10.0]`; o valor efetivo da configuração instalada não foi verificado. `ApprenticeCodexServerConfig.savedAbsoluteTickClampMaxTicks=6000` (faixa `[0, Integer.MAX_VALUE]`) é um limite de config do servidor, não duração desta magia.

## 2. Localizadores para o Codex

| Elemento | Localizador |
|---|---|
| Registro | `SpellRegistry.reg("field_overseer", FieldOverseer::new)` |
| Config | `UNCOMMON`, nível 5, cooldown `30.0`, `LIGHTNING_RESOURCE`, `CastType.LONG` |
| Coeficientes | <init>: `baseSpellPower=1200`, `spellPowerPerLevel=200`, `baseManaCost=50`, `manaCostPerLevel=20`, `castTime=40` |
| Dano | `power/100 * DamageMultiplierServerConfig.damageMultiplier(FIELD_OVERSEER)` |
| Geometria | raio `24`, targeting/placement `12`, `PlacementHelper.resolve` com `makePlacementAabb` |
| Recursos da staff | HP `10+5*(level-1)`; mana por ataque `40+20*(level-1)`; mana máx. `5 ×` mana por ataque |
| Duração / recast | `getDuration()=6000` ticks; `getRecastCount()=2` |
| Cast data | `Position`, `Staff`, `Dimension` em `FieldOverseerCastData` |

Bytecode: `javap -classpath <JAR 1.0.1.1> -p -s -c`: `scratch/lightning10_evidence/javap1011_lightning10.txt` (dez raízes, 1.602.909 bytes, EXIT=0, SHA-256 `AB14457E4EBA0F2ED2F00A30F24E6D7C127580991E5F639499815BFC006C0056`) e `scratch/lightning10_evidence/javap1011_common.txt` (classes comuns, 156.665 bytes, EXIT=0, SHA-256 `A73D7501E979FBAB5B546024A086CE01EA682444DFCE3FD384B8A67AFB449FC3`). Decompilação de apoio: `scratch/lightning10_sources.txt` (Vineflower 1.12.0, 47 fontes, 405.336 bytes, SHA-256 `FEDE931C022B69B372AAC7AD3CDA07190D8B8DCDB3A69E116A0C416301DF592B`) e `scratch/lightning10_extract.txt` (1.974 linhas, 161.244 bytes, SHA-256 `2C3E1B290801A7B52D0522FE30D601CA3CF9C171E0EC7DA1DE0B6566963FEED1`). O ID textual `field_overseer` foi confirmado como `reg(...)` em `SpellRegistry.java` do artefato 1.0.1.1; números de registry não foram inferidos e permanecem `NÃO VERIFICADOS`. `DamageTypes.java` registra a chave de dano desta raiz. Constantes e fórmulas decisivas foram confrontadas com o bytecode; em divergência, o bytecode prevalece.

## 3. Casting / execução

1. `checkPreCastConditions` retorna `true` imediatamente quando já existe recast; caso contrário valida o placement com `PlacementHelper`.
2. `captureClientBlockTarget` e `getClientPlacementPreview` usam alcance `12` e rejeitam preview quando há staff próxima.
3. `onCast` cria a staff com HP, mana interna, dano, raio e duração calculados, gravando posição, entidade e dimensão no cast data.
4. A staff dispara contra alvos no raio `24`, consomem mana interna por ataque e são gerenciadas por `FieldOverseerManager`/`FieldOverseerEvents`.
5. Recast consulta `PlayerRecasts`; `getDuration()=6000` e `getRecastCount()=2` são grandezas declaradas na raiz, não verificação de duração efetiva em execução.

## 4. Targeting / geometria

| Propriedade | Valor e consumidor |
|---|---|
| Alvo | entidades válidas no raio `24` da staff, com filter provider-owned |
| Filtro | `PlacementHelper` para bloco; filtro de combate resolvido na staff/manager |
| Área | raio `24` de dano; `12` blocos de targeting/placement |
| Dano / tipo de dano | `power/100 * FIELD_OVERSEER`; `DamageTypes.FIELD_OVERSEER` |
| Tempo | duração `6000` ticks declarada; `2` recasts; `castTime=40` |
| Persistência | `FieldOverseerCastData` com posição, UUID da staff e dimensão |

## 5. Resultado

- Ocupa o nicho de staff temporária posicionada com recursos internos e ataques autônomos.
- Cada ataque da staff é efeito-filho do mesmo cast; não debita mana do jogador por disparo na raiz.
- Sem cura demonstrada (`N/A` com justificativa: fluxo de torre posicionada). `FieldOverseerJadeProvider` e o render event são apresentação, não dano.

## 6. Scaling e caps

| Parâmetro | Fórmula literal | Unidade / ownership |
|---|---|---|
| Spell power | `1200 + 200*(level-1)` declarado; efetivo **NÃO VERIFICADO** |
| Dano | `power/100 * FIELD_OVERSEER`; default `1.0`, faixa `[0.1,10.0]`; instalado **NÃO VERIFICADO** |
| Staff HP | `10 + 5*(level-1)` declarado |
| Mana da staff | `40+20*(level-1)` por ataque; máximo `5 ×` esse valor |
| Raio / targeting | `24` blocos de dano; `12` blocos de placement |
| Mana do jogador | `50 + 20*(level-1)` declarado; efetivo **NÃO VERIFICADO** |
| Cooldown / duração | `30.0` s declarado; `6000` ticks no `getDuration()`; efetivos **NÃO VERIFICADOS** |

## 7. Possibilidades de perks

- **A — atributo nativo:** parâmetros respondem a `getSpellPower` e ao nível declarados pelo host; valores reais dependem de host/config.
- **B — callback verificado:** os métodos listados são call sites internos da raiz/entidade, não hook externo de mutação homologado.
- **C — adapter condicionado:** alterar dano, contagem ou geometria exigiria substituir raiz/entidade com risco de duplicar disparos ou dano. **CONDICIONADO**.
- **D — sem hook demonstrado:** nenhuma API segura de mutação por perk foi demonstrada neste recorte. **NO_MUTATION** / fail-closed.

- `mutating_hook = NOT_VERIFIED`; `mutation = NO_MUTATION` (fail-closed).

## 8. Causalidade

`pre-cast valida placement 12 → onCast cria staff (HP 10+5*(n-1), mana 40+20*(n-1), raio 24, 6000 ticks) → ataques consomem mana interna → recast 2 com cast data Position/Staff/Dimension`.

## 9. Concepção de nova magia

Assinatura ocupada: torre posicionada com recursos próprios, duração declarada longa e recast limitado. Nenhuma implementação foi realizada.

## 10. Verificação e pendências

- ✅ identidade/hash, `UNCOMMON/5/30.0`, `LIGHTNING_RESOURCE`, `LONG`, `1200/200/50/20/40`, raio `24`, targeting `12`, HP `10+5*(level-1)`, mana por ataque `40+20*(level-1)`, máx. `5×`, duração `6000`, recast `2` e cast data `Position/Staff/Dimension` confirmados no artefato 1.0.1.1.
- ✅ registry ID textual confirmado em `SpellRegistry.java`; IDs numéricos não inferidos.
- ⚠️ multiplicador instalado, mana/cooldown/poder/nível/raridade efetivos e comportamento em execução permanecem `NÃO VERIFICADOS`.
- ⚠️ `physical_qa=NOT_TESTED`: sem Survival, cast real, PvP, servidor dedicado ou reload.
- ⚠️ Universo integral do provider não encerrado; `lightning_arrow` existe no mesmo JAR sem ficha neste lote. Homologação integral permanece `NOT_CERTIFIED`.

## Localizadores para Codex — resumo operacional

Assinatura ocupada: torre posicionada com recursos próprios, duração declarada longa e recast limitado. Nenhuma implementação foi realizada.

- Artefato exato: `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-256 `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86`.
- Consultar [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md).
