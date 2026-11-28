# Frost Rune

**Estado do contrato:** ✅ `COMPLETE_PERK_READY` — `STATIC_TECHNICAL_CATALOG_ONLY` · `SHA_EXACT_BINARY_BEHAVIOR` · `mutating_hook=NOT_VERIFIED` · `mutation=NO_MUTATION` · `physical_qa=NOT_TESTED` · `perk_certification=NOT_CERTIFIED`.

> O ✅ cobre exclusivamente a documentação estática SHA-exata deste objeto. Não homologa hook mutador, execução no pack, configuração efetiva, universo integral do provider nem QA físico.

## 1. Identidade e proveniência

| Campo | Valor verificado |
|---|---|
| Provider | Apprentice's Codex |
| Mod ID | `apprenticecodex` |
| Registry ID | `apprenticecodex:frost_rune` |
| Host | Iron's Spells 'n Spellbooks (`AbstractSpell`) |
| Interfaces | `IClientBlockTargetingSpell`; `IClientPlacementPreviewSpell`; `FrostRuneCastData` pertence à raiz |
| Escola | `SchoolRegistry.ICE_RESOURCE` (Ice) |
| Raridade mínima declarada | `UNCOMMON` |
| Níveis declarados | 1–5 (`setMaxLevel(5)`) |
| Tipo de cast | `LONG` |
| Cooldown declarado | `8.0 s` |
| Recurso | Mana do Iron's (`baseManaCost=50`, `manaCostPerLevel=10`) |
| JAR exato | `apprentice_codex-1.0.1.1-mc1.21.1.jar` |
| SHA-256 do JAR | `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86` |
| SHA-1 do JAR | `A3F9C73EBD77D15B7E77AE14F4D0F695FEC3B7CF` |
| Ambiente | Minecraft 1.21.1 · NeoForge · Java 21 (JDK 21.0.12 na inspeção) |
| Classe de implementação | `jp.aquafactory.apprenticecodex.spell.frostrune.FrostRune` |
| Auxiliares da mesma raiz | `FrostRuneCastData`, `FrostRuneTrapBlock`, `FrostRuneTrapBlockEntity`, `FrostRuneTrapBlockEntityRenderer`, `FrostRuneTrapModel`, `PlacementHelper`, `effect.FrostTrapped`, `BlockRegistry.FROST_RUNE_TRAP`, `DamageTypes.FROST_RUNE` |
| Evidência compartilhada | [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md) |

As versões 0.9.7.1 e 1.0.1 permanecem como histórico; nenhum valor foi reaproveitado sem confirmação no artefato físico 1.0.1.1. Coeficientes/defaults lidos no JAR não são os valores efetivos instalados: mana, cooldown, spell power, nível, raridade e multiplicadores do host permanecem `NÃO VERIFICADOS`. Para chaves de `DamageMultiplierKey`, o `DamageMultiplierServerConfig` declara default `1.0` e faixa `[0.1,10.0]`; o valor efetivo da configuração instalada não foi verificado.

## 2. Localizadores para o Codex

| Elemento | Localizador |
|---|---|
| Registro | `SpellRegistry.reg("frost_rune", FrostRune::new)` |
| Config | `UNCOMMON`, nível 5, cooldown `8.0`, `ICE_RESOURCE`, `CastType.LONG` |
| Coeficientes | <init>: `baseSpellPower=1200`, `spellPowerPerLevel=200`, `baseManaCost=50`, `manaCostPerLevel=10`, `castTime=20` |
| Dano | `power/100 * DamageMultiplierServerConfig.damageMultiplier(DamageMultiplierKey.FROST_RUNE)` |
| Sobrevida | `round(20 * power / 2)` ticks, gravados como `SurviveTicks` |
| Alcance | `4 + power/150` blocos |
| Placement | `PlacementHelper.MAX_DOWNWARD_SEARCH=3`; raycast de olho `ClipContext.Block.COLLIDER`/`Fluid.NONE`; varredura descendente `0..3`; exige `canBeReplaced`, suporte e `noCollision` |
| Armadilha | `ARM_DELAY_TICKS=60`, `DETONATE_REMOVE_DELAY_TICKS=20`, `SLOW_DURATION_TICKS=40`, `FROST_TRAPPED_DURATION_TICKS=100`, `SLOW_AMPLIFIER=4` |
| Geometria | `DETECTION_TANGENT_HALF_EXTENT=1.5`, `DETECTION_NORMAL_EXTENT=2.0`, `BLAST_HALF_EXTENT=2.5` (AABB `±2.5`) |
| NBT | `OwnerUuid`, `Damage`, `SurviveTicks`, `AgeTicks`, `Detonating`, `DetonateAge`, `Expired`, `VisualNorth` |
| Liquidação | `CombatTools.applySpellDamage(..., DamageTypes.FROST_RUNE, NO_KNOCKBACK)`; Slowness e `FrostTrapped` somente após dano bem-sucedido |

Bytecode: scratch/ice3_evidence/javap1011_ice3.txt (`javap -classpath <JAR> -p -s -c`, 32 classes, 734.130 bytes, EXIT=0, SHA-256 `E0D702021ECD09375BF4B6A47008BC92DECE3EDB7B88F6C4C5A8381AF025D9AD`, SHA-1 `8BACC9A01FD090D3215AD818EAB27E59C6C28849`). Decompilação de apoio: scratch/ice3_sources.txt (fontes Vineflower 1.12.0 das três raízes e auxiliares, 3.664 linhas, 172.733 bytes, EXIT=0, SHA-256 `CEC63CE934C8CC34A7F4B2DC9EBB5C5B2DB852A0C8FC53D37A5CADD9168E55A1`, SHA-1 `985C4A7AB623459EB6193DA11352DA09615AD9CA`). Os IDs textuais foram confirmados como `reg(...)` em `SpellRegistry.java` do artefato 1.0.1.1; números de registry não foram inferidos e permanecem `NÃO VERIFICADOS`. Constantes e fórmulas decisivas foram confrontadas com o bytecode; em divergência, o bytecode prevalece.

## 3. Casting / execução

1. `checkPreCastConditions` usa `PlacementHelper` e grava posição e orientação de suporte em `FrostRuneCastData`.
2. `onCast` revalida o alvo, exige `canSurvive`/`canBeReplaced`, coloca `BlockRegistry.FROST_RUNE_TRAP` e inicializa a block entity com UUID do owner, dano e `SurviveTicks`.
3. `onServerCastComplete` limpa os cast data; a rune passa a existir como bloco e block entity.
4. `FrostRuneTrapBlockEntity.serverTick` incrementa `AgeTicks`,arma após `60` ticks, verifica a caixa de detecção e expira ao atingir `SurviveTicks`.
5. O gatilho exclui o owner; entidades de item e projéteis válidos também podem disparar. As flags `Detonating`/`Expired` impedem segundo blast pela mesma remoção.
6. `applyBlast` deduplica IDs e liquida dano com `NO_KNOCKBACK`; Slowness `40/4` e `FrostTrapped` `100/0` são aplicados apenas se `CombatTools.applySpellDamage` retornou sucesso.
7. A remoção natural agenda a animação e a remoção final em `20` ticks; `96` partículas de snow dust e `64` de spark são apresentação servidor, não dano.

## 4. Targeting / geometria

| Propriedade | Valor e consumidor |
|---|---|
| Alvo | bloco de placement e, após armar, entidades na caixa de detecção/blast |
| Filtro | `CombatTools.isValidCombatTarget`; owner excluído do gatilho; itens e projéteis podem disparar |
| Área | detecção `1.5` tangente / `2.0` normal; blast AABB `±2.5` (5×5×5) |
| Dano / tipo de dano | `power/100 * FROST_RUNE`; `DamageTypes.FROST_RUNE`; `NO_KNOCKBACK` |
| Tempo | armamento `60` ticks; detonação→remoção `20` ticks; sobrevida `round(20*power/2)` ticks |
| Persistência | block entity com NBT; não é projétil nem entidade de efeito independente |

## 5. Resultado

- Ocupa o nicho de rune terrestre validada no servidor, armadilha por proximidade e burst frio com lentidão.
- A rune não cria segunda liquidação de custo, XP ou Mastery; o dano é provider-owned.
- `Slowness 40/4` e `FrostTrapped 100/0` são efeitos-filho do mesmo blast, não novas magias.
- Sem invocação de criatura, projétil próprio ou cura (`N/A` com justificativa: fluxo de bloco/armadilha).

## 6. Scaling e caps

| Parâmetro | Fórmula literal | Unidade / ownership |
|---|---|---|
| Spell power | `1200 + 200*(level-1)` declarado; efetivo **NÃO VERIFICADO** |
| Dano | `power/100 * FROST_RUNE`; default `1.0`, faixa `[0.1,10.0]`; valor instalado **NÃO VERIFICADO** |
| Sobrevida | `round(20*power/2)` ticks; depende do poder efetivo |
| Alcance | `4 + power/150` blocos; depende do poder efetivo |
| Mana | `50 + 10*(level-1)` declarado; efetivo **NÃO VERIFICADO** |
| Cooldown | `8.0` s declarado; efetivo **NÃO VERIFICADO** |
| Cast time | `20` ticks no construtor, com `CastType.LONG` |

## 7. Possibilidades de perks

- **A — atributo nativo:** dano, sobrevida e alcance respondem a `getSpellPower`; valores reais dependem do host/config.
- **B — callback verificado:** `serverTick`, `applyBlast` e o placement são call sites internos da raiz, não hook externo de mutação.
- **C — adapter condicionado:** mudar raio de blast, gatilho ou sobrevida exigiria substituir a block entity com risco de dupla detonação. **CONDICIONADO**.
- **D — sem hook demonstrado:** nenhuma API segura para alterar a armadilha por perk sem modificar runtime/config. **NO_MUTATION** / fail-closed.

- `mutating_hook = NOT_VERIFIED`; `mutation = NO_MUTATION` (fail-closed).

## 8. Causalidade

`pre-cast resolve bloco → onCast cria block entity → 60 ticks de armamento → detecção → blast com dedupe → Slowness/FrostTrapped → remoção em 20 ticks`.

## 9. Concepção de nova magia

Assinatura ocupada: armadilha de terreno com owner, dano, sobrevida finita e detonação única por remoção. Nenhuma implementação foi realizada.

## 10. Verificação e pendências

- ✅ identidade/hash, `UNCOMMON/5/8.0`, `ICE_RESOURCE`, `LONG`, `1200/200/50/10/20`, fórmulas de dano/sobrevida/alcance, constantes da armadilha, AABB, NBT, tipo de dano e `NO_KNOCKBACK` confirmados no artefato 1.0.1.1.
- ✅ registry ID textual `frost_rune` confirmado; IDs numéricos não inferidos.
- ⚠️ multiplicador instalado, mana/cooldown/poder efetivos e comportamento real de trigger não verificados.
- ⚠️ `physical_qa=NOT_TESTED`: sem Survival, placement real, detonação real ou PvP.
- ⚠️ Universo integral do provider não encerrado; homologação integral permanece `NOT_CERTIFIED`.

## Localizadores para Codex — resumo operacional

Assinatura ocupada: armadilha de terreno com owner, dano, sobrevida finita e detonação única por remoção. Nenhuma implementação foi realizada.

- Artefato exato: `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-256 `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86`.
- Consultar [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md).
