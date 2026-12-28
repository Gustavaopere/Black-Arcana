# Ars Additions — Recall

Status: `SOURCE-PINNED 21.3.0 / SEMANTICS AUDITED / TARGET-VALIDATION QA PENDING`

- Provider: Ars Additions
- Type: Form / `AbstractCastMethod`
- Registry path: provider-generated `glyph_recall`
- Display name: Recall
- Default tier: III
- Default mana cost: 50
- Compatible augments: none
- Invalid combination: Mark
- Source class: `MethodRecall`

## Provider-native behavior

All cast entry points delegate to `cast(context, caster, resolver)`. Recall:

1. obtains a provider `UnstableReliquary` from the cast context/caster;
2. fails when the Reliquary is absent;
3. requires server-side execution;
4. reads the provider `MARK_DATA` component;
5. fails when no mark exists;
6. delegates the actual remote resolution to that `MarkData` implementation.

`ArsNouveauRegistry` also registers an explicit Spell Turret behavior for Recall, so turret resolution is provider-native rather than a Black Arcana automation hook.

## Configured reference costs

The 21.3.0 server config exposes default Reliquary costs of:

- player target: 1000 durability units;
- entity target: 250;
- location target: 50.

These are source defaults, not proof of the effective modpack config.

## Black Arcana boundary

Recall is a provider-owned remote target resolver. Black Arcana must not re-resolve the same mark, duplicate Reliquary cost, or treat stored provider references as authoritative Black Arcana target admission.

Cross-dimension/unloaded/removed-target behavior remains a runtime QA surface and must fail closed for any future integration that cannot prove a safe provider seam.

Source checkpoint: `Jarva/Ars-Additions@91f102a90dc058cf40e4eac5a67a881e48b856b4` (`MethodRecall`, `ArsNouveauRegistry`, `ServerConfig`).

## Engenharia para perks — execução exata 21.3.0

- **Classe pinada:** [`MethodRecall.java`](https://github.com/Jarva/Ars-Additions/blob/91f102a90dc058cf40e4eac5a67a881e48b856b4/src/main/java/com/github/jarva/arsadditions/common/glyph/MethodRecall.java); commit `91f102a90dc058cf40e4eac5a67a881e48b856b4`, versão de source 21.3.0.
- **All cast entrypoints:** `onCast`, `onCastOnBlock(UseOnContext)`, `onCastOnBlock(BlockHitResult)` and `onCastOnEntity` delegate to `cast(context,caster,resolver)`. The `UseOnContext` branch fails if `context.getPlayer()==null`.
- **Exact failure gates:** `cast` returns `CastResolveType.FAILURE` if no Reliquary, if caster world is not `ServerLevel`, or if `reliquary.get(MARK_DATA)` is null. Otherwise returns `mark.cast(context,reliquary,serverLevel,caster,resolver)`; that **downstream** implementation owns target lookup, durability debit and actual resolution.
- **Spell grammar:** `addDefaultInvalidCombos` adds `EffectMark.INSTANCE.getRegistryName()`; default mana 50 and no augments. **Perks:** do not substitute a Black Arcana target lookup, or treat `SUCCESS` and actual hit/damage as equivalent. Config defaults Reliquary player/entity/location 1000/250/50 are separate from spell mana and require downstream proof.
- **Estado:** ✅ classe versionada e entrada source-audited; ⚠️ diferença host Ars 5.14.0 versus build baseline 5.11.2, config instalada, helpers/callback, runtime e Survival ainda não aprovados; ⛔ nenhuma perk RPG/adaptador Black Arcana foi implementado ou testado. Não duplicar mana, Source, inventário ou resolução do provider.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CATÁLOGO TÉCNICO ESTÁTICO (`PINNED_SOURCE_PLUS_SHA_EXACT_BINARY_IDENTITY`, 21.3.0); ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete campos abaixo; não homologa mutação, config efetiva, execução real, universo integral do provider nem implementação na main.

- Artefato exato: `ars_additions-1.21.1-21.3.0.jar`, SHA-1 `ce2440b606acb20b79a42bf7c6c24d163c93241f` (1458261 bytes); host `ars_nouveau-1.21.1-5.14.0.jar`, SHA-1 `34172009aa3bdef9449e863c4223fdbe947a891d`.
- Source fixado: `Jarva/Ars-Additions@91f102a90dc058cf40e4eac5a67a881e48b856b4`.
- Identidade binária: [5 raízes mágicas exatas](../HOST-GLYPH-IDS-EXACT-5.14.0.md) e [chamadas de registro no JAR](../BINARY-REGISTRATION-21.3.0.md).

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | `ars_additions:glyph_recall` (`MethodRecall`), tier III; ID derivado pelo prefixo verificado do host. | [HOST-GLYPH-IDS-EXACT-5.14.0](../HOST-GLYPH-IDS-EXACT-5.14.0.md) |
| Comportamento | Obtém Reliquary, exige `ServerLevel`, lê `MARK_DATA` e delega a resolução remota ao `MarkData`; falha explícita nos três gates. | esta ficha |
| Parâmetros e escala | Mana 50, sem augments, combinação inválida com Mark; custos Reliquary 1000/250/50 são defaults de source do downstream. | esta ficha |
| Alvo, área, duração | Target lookup, débito de durabilidade e resolução pertencem ao `MarkData` downstream; esta classe não os executa. | esta ficha |
| Custos e aprendizagem | Mana-padrão 50; débito de durabilidade é do downstream. Config instalada e valores efetivos NÃO VERIFICADOS. | esta ficha |
| Integração e autoridade | Resolver remoto é provider-owned; não substituir por lookup RPG/Black Arcana nem tratar SUCCESS como hit confirmado; fail-closed. | [PERK-ENGINEERING-MATRIX-21.3.0](../PERK-ENGINEERING-MATRIX-21.3.0.md) |
| Grau de validação | Source imutável + identidade compilada no artefato SHA-exato; comportamento downstream, compatibilidade de host e QA pendentes. | [BINARY-REGISTRATION-21.3.0](../BINARY-REGISTRATION-21.3.0.md) |

`mutating_hook = NOT_VERIFIED`; `physical_qa = NOT_TESTED`; `mutation = NO_MUTATION` (fail-closed).

## Consumidor em Ars Nouveau 5.14.0

`MethodRecall.cast` @75 delega pela interface `MarkData`. Em `LocationMarkData.cast` @4–20 a dimensão precisa coincidir. A direção inicial vem de `LivingEntity.getDirection` @23. Para `TileCaster`, @51 substitui essa face. Em 5.14.0 o host usa `Direction.getNearest(shootingAngle)` se houver vetor e, sem ele, `FACING` com norte como padrão. `BlockHitResult` @56–80 aponta o centro da posição marcada e usa `inside=false`. @94 entrega o hit ao resolver antes do pedido de desgaste @101. Variar a mira da torre com marca fixa pode mudar a face consumida pelo efeito seguinte. A verificação de dimensão não comprova permissão de alterar o bloco. Testar um efeito sensível à face e registrar o débito mesmo se o consumidor não aceitar o efeito.

[Conferência do JAR 21.3.0 e do host Ars Nouveau 5.14.0](../HOST-GLYPH-IDS-EXACT-5.14.0.md). `STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`.
