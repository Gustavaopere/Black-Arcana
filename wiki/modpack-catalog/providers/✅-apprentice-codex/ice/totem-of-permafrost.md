# Totem of Permafrost

**Estado do contrato:** ✅ `COMPLETE_PERK_READY` — `STATIC_TECHNICAL_CATALOG_ONLY` · `SHA_EXACT_BINARY_BEHAVIOR` · `mutating_hook=NOT_VERIFIED` · `mutation=NO_MUTATION` · `physical_qa=NOT_TESTED` · `perk_certification=NOT_CERTIFIED`.

> O ✅ cobre exclusivamente a documentação estática SHA-exata deste objeto. Não homologa hook mutador, execução no pack, configuração efetiva, universo integral do provider nem QA físico.

## 1. Identidade e proveniência

| Campo | Valor verificado |
|---|---|
| Provider | Apprentice's Codex |
| Mod ID | `apprenticecodex` |
| Registry ID | `apprenticecodex:totem_of_permafrost` |
| Host | Iron's Spells 'n Spellbooks (`AbstractSpell`) |
| Interfaces | `IClientBlockTargetingSpell`; `IClientBlockTargetCaptureSpell`; `IClientPlacementPreviewSpell`; `TotemOfPermafrostCastData` pertence à raiz |
| Escola | `SchoolRegistry.ICE_RESOURCE` (Ice) |
| Raridade mínima declarada | `UNCOMMON` |
| Níveis declarados | 1–5 (`setMaxLevel(5)`) |
| Tipo de cast | `INSTANT` |
| Cooldown declarado | `12.0 s` |
| Recurso | Mana do Iron's (`baseManaCost=30`, `manaCostPerLevel=15`) |
| JAR exato | `apprentice_codex-1.0.1.1-mc1.21.1.jar` |
| SHA-256 do JAR | `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86` |
| SHA-1 do JAR | `A3F9C73EBD77D15B7E77AE14F4D0F695FEC3B7CF` |
| Ambiente | Minecraft 1.21.1 · NeoForge · Java 21 (JDK 21.0.12 na inspeção) |
| Classe de implementação | `jp.aquafactory.apprenticecodex.spell.totemofpermafrost.TotemOfPermafrost` |
| Auxiliares da mesma raiz | `TotemOfPermafrostCastData`, `TotemOfPermafrostTotemEntity`, `PlacementHelper`, `TotemOfPermafrostPulsePacket`, `TotemOfPermafrostPulseRenderEvent`, `EntityRegistry.TOTEM_OF_PERMAFROST_TOTEM`, `DamageTypes.TOTEM_OF_PERMAFROST` |
| Evidência compartilhada | [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md) |

As versões 0.9.7.1 e 1.0.1 permanecem como histórico; nenhum valor foi reaproveitado sem confirmação no artefato físico 1.0.1.1. Coeficientes/defaults lidos no JAR não são os valores efetivos instalados: mana, cooldown, spell power, nível, raridade e multiplicadores do host permanecem `NÃO VERIFICADOS`. Para chaves de `DamageMultiplierKey`, o `DamageMultiplierServerConfig` declara default `1.0` e faixa `[0.1,10.0]`; o valor efetivo da configuração instalada não foi verificado.

## 2. Localizadores para o Codex

| Elemento | Localizador |
|---|---|
| Registro | `SpellRegistry.reg("totem_of_permafrost", TotemOfPermafrost::new)` |
| Config | `UNCOMMON`, nível 5, cooldown `12.0`, `ICE_RESOURCE`, `CastType.INSTANT` |
| Coeficientes | <init>: `baseSpellPower=200`, `spellPowerPerLevel=150`, `baseManaCost=30`, `manaCostPerLevel=15`, `castTime=0`; recast `2` |
| Dano | `power/100 * DamageMultiplierServerConfig.damageMultiplier(TOTEM_OF_PERMAFROST)` |
| Geometria | raio `3`, targeting `8`, `getDuration()=120` ticks passados ao `RecastInstance` |
| Slowness | `min(2, Math.round(power/500))` |
| Pulsos | `FIRST_PULSE_TICK=10`, `PULSE_INTERVAL_TICK=15` |
| Congelamento | `FREEZE_TICK_INCREMENT=40`, `MAX_FREEZE_TICK=300`, `SLOWNESS_DURATION_TICK=40` |
| consumidor | `setTicksFrozen(Math.min(300, getTicksFrozen()+40))` e `addEffect(MOVEMENT_SLOWDOWN, 40, amp, false, true, true)` |
| AABB / LOS | `AABB.ofSize(posicao, radius*2+1, 3, radius*2+1)`; `RaycastTools.hasLineOfSight`; `NO_KNOCKBACK` |
| Recast | `PlayerRecasts.getRecastInstance("totem_of_permafrost")` remove o totem salvo em cast data |

Bytecode: scratch/ice3_evidence/javap1011_ice3.txt (`javap -classpath <JAR> -p -s -c`, 32 classes, 734.130 bytes, EXIT=0, SHA-256 `E0D702021ECD09375BF4B6A47008BC92DECE3EDB7B88F6C4C5A8381AF025D9AD`, SHA-1 `8BACC9A01FD090D3215AD818EAB27E59C6C28849`). Decompilação de apoio: scratch/ice3_sources.txt (fontes Vineflower 1.12.0 das três raízes e auxiliares, 3.664 linhas, 172.733 bytes, EXIT=0, SHA-256 `CEC63CE934C8CC34A7F4B2DC9EBB5C5B2DB852A0C8FC53D37A5CADD9168E55A1`, SHA-1 `985C4A7AB623459EB6193DA11352DA09615AD9CA`). Os IDs textuais foram confirmados como `reg(...)` em `SpellRegistry.java` do artefato 1.0.1.1; números de registry não foram inferidos e permanecem `NÃO VERIFICADOS`. Constantes e fórmulas decisivas foram confrontadas com o bytecode; em divergência, o bytecode prevalece.

## 3. Casting / execução

1. `checkPreCastConditions` usa `PlacementHelper` para resolver a posição e rejeita outro totem na caixa de placement.
2. `onCast` revalida o alvo, cria `TotemOfPermafrostTotemEntity` com owner, âncora, dano, lentidão e raio, grava o UUID em cast data e registra `RecastInstance` com contagem `2`.
3. Recast consulta `PlayerRecasts`; `onRecastFinished` remove a entidade armazenada em vez de criar uma segunda instância independente.
4. `tickOnServer` descarta o totem se o owner morreu ou mudou de nível; mantém a âncora enquanto `PlacementHelper.hasSupportBelow` é verdadeiro.
5. O pulso começa no tick `10` e repete a cada `15` ticks enquanto a entidade não é descartada; `getDuration()=120` alimenta o `RecastInstance`, sem consumo direto demonstrado no `tickOnServer`.
6. `pulse` cria AABB `radius*2+1 / 3 / radius*2+1`, resolve alvos únicos e exige linha de visão.
7. `CombatTools.applySpellDamage(..., DamageTypes.TOTEM_OF_PERMAFROST, NO_KNOCKBACK)` é executado; somente após sucesso o alvo recebe `setTicksFrozen(min(300, atual+40))` e `MOVEMENT_SLOWDOWN` `40/amp`.
8. `TotemOfPermafrostPulsePacket` e `TotemOfPermafrostPulseRenderEvent` são apresentação de cliente. A entidade tem `shouldBeSaved()=false`, `removeWhenFarAway=false`, `isPushable=false` e não é atacável normalmente.

## 4. Targeting / geometria

| Propriedade | Valor e consumidor |
|---|---|
| Alvo | entidades válidas no AABB do pulso, com linha de visão |
| Filtro | `CombatTools.resolveUniqueCombatTargets` e `RaycastTools.hasLineOfSight` |
| Área | `radius*2+1 / 3 / radius*2+1` com raio `3`; targeting `8` blocos |
| Dano / tipo de dano | `power/100 * TOTEM_OF_PERMAFROST`; `DamageTypes.TOTEM_OF_PERMAFROST`; `NO_KNOCKBACK` |
| Tempo | `RecastInstance` `120` ticks; primeiro pulso `10`; intervalo `15`; slow `40`; freeze até `300` |
| Persistência | entidade não salva (`shouldBeSaved()=false`); recast guarda apenas UUID/cast data |

## 5. Resultado

- Ocupa o nicho de totem temporário de área com pulsos repetidos, dano frio e restrição de movimento.
- Cada pulso é efeito-filho do mesmo cast; não debita mana nem cooldown adicionais.
- `setTicksFrozen` e `MOVEMENT_SLOWDOWN` são condicionados ao sucesso de dano e pertencem à mesma raiz.
- Sem invocação salva, projétil próprio ou cura (`N/A` com justificativa: entidade de área não salva, ligada ao owner e ao recast).

## 6. Scaling e caps

| Parâmetro | Fórmula literal | Unidade / ownership |
|---|---|---|
| Spell power | `200 + 150*(level-1)` declarado; efetivo **NÃO VERIFICADO** |
| Dano por pulso | `power/100 * TOTEM_OF_PERMAFROST`; default `1.0`, faixa `[0.1,10.0]`; instalado **NÃO VERIFICADO** |
| Slowness amp | `min(2, round(power/500))`; depende do poder efetivo |
| Raio / targeting | `3` blocos / `8` blocos, declarados no JAR |
| Duração do `RecastInstance` | `120` ticks no construtor; efeito efetivo no recast **NÃO VERIFICADO** |
| Mana | `30 + 15*(level-1)` declarado; efetivo **NÃO VERIFICADO** |
| Cooldown | `12.0` s declarado; efetivo **NÃO VERIFICADO** |
| Cast time | `0` ticks, coerente com `CastType.INSTANT` |

## 7. Possibilidades de perks

- **A — atributo nativo:** dano e amplificador respondem a `getSpellPower`; valores reais dependem do host/config.
- **B — callback verificado:** `tickOnServer`, `pulse` e `onRecastFinished` são call sites internos, não hook externo de mutação.
- **C — adapter condicionado:** alterar raio, intervalo de pulso ou duração exigiria substituir a entidade com risco de duplicar pulses/cleanup. **CONDICIONADO**.
- **D — sem hook demonstrado:** nenhuma API segura para converter o totem em área permanente ou mudar o recast por perk. **NO_MUTATION** / fail-closed.

- `mutating_hook = NOT_VERIFIED`; `mutation = NO_MUTATION` (fail-closed).

## 8. Causalidade

`pre-cast valida posicao → onCast cria entidade e RecastInstance → tick 10 e cada 15 ticks gera pulso em AABB com LOS → dano bem-sucedido congela e aplica Slowness → recast remove`.

## 9. Concepção de nova magia

Assinatura ocupada: área temporária recastável com pulsos periódicos, freeze incremental e lentidão. Nenhuma implementação foi realizada.

## 10. Verificação e pendências

- ✅ identidade/hash, `UNCOMMON/5/12.0`, `ICE_RESOURCE`, `INSTANT`, `200/150/30/15/0`, recast `2`, raio `3`, targeting `8`, `getDuration()=120` no `RecastInstance`, `min(2,round(power/500))`, `10/15/40/300/40`, AABB `radius*2+1/3/radius*2+1`, LOS, `NO_KNOCKBACK` e `shouldBeSaved()=false` confirmados no artefato 1.0.1.1.
- ✅ registry ID textual `totem_of_permafrost` confirmado; IDs numéricos não inferidos.
- ⚠️ multiplicador instalado, mana/cooldown/poder efetivos e pulses reais não verificados.
- ⚠️ `physical_qa=NOT_TESTED`: sem Survival, placement real, recast real, PvP ou reload.
- ⚠️ Universo integral do provider não encerrado; homologação integral permanece `NOT_CERTIFIED`.

## Localizadores para Codex — resumo operacional

Assinatura ocupada: área temporária recastável com pulsos periódicos, freeze incremental e lentidão. Nenhuma implementação foi realizada.

- Artefato exato: `apprentice_codex-1.0.1.1-mc1.21.1.jar`, SHA-256 `9C5244E75DBCA95BDAF48A85F0C189F8456149D1220BAD5FF339A86BCE04AC86`.
- Consultar [`EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md`](../EXACT-TECHNICAL-CONTRACTS-1.0.1.1.md).
