# Precise Delay

State: `SOURCE-PINNED 1.6.15 / RUNTIME QA PENDING`

- Registry id: `ars_controle:glyph_precise_delay`
- Kind: Effect
- Tier: II
- School: Manipulation
- Base mana: 0
- Scribe XP: 55

## Acquisition

Ars glyph recipe inputs:

- `ars_nouveau:manipulation_essence`
- `minecraft:clock`
- `minecraft:comparator`

## Executable behavior

If there is still spell content after this part, it schedules the remainder through Ars Nouveau's `DelayedSpellEvent` / server `EventQueue`.

Delay duration is:

`1 << ExtendTimeCount`

That is `2^n` ticks for `n` Extend Time augments. The addon allows Extend Time up to 20 on this glyph and overrides its augment mana contribution to 0. A provider client packet presents the delay effect nearby; that packet is presentation, not authority.

If the spell is already at its end, the glyph returns without scheduling additional work.

## Boundary

The delayed continuation remains the same Ars spell causal chain. Black Arcana must not charge a second resource/cooldown/Mastery/Arcane Danger settlement when the delayed event resumes.

## Engenharia para perks — execução pinada à release 1.6.16

- **Source exato 1.6.16:** [EffectPreciseDelay.java](https://github.com/Vonr/Ars-Controle/blob/14c5f4770a9ec265491fb9a7ae1a60a2123dfbc0/src/main/java/dev/qther/ars_controle/spell/effect/EffectPreciseDelay.java), `Vonr/Ars-Controle@14c5f4770a9ec265491fb9a7ae1a60a2123dfbc0`. Registrado no JAR físico 1.6.16; *identidade binária* comprovada separadamente, execução ainda sem teste de equivalência de método a bytecode.
- **Agendamento real:** `sendPacket` sai sem agendar se `currentIndex>=spell.size()`; senão calcula `duration=1 << getBuffCount(AugmentExtendTime.INSTANCE)` e cria `DelayedSpellEvent` com duração efetiva `duration` quando não há evento retrasado anterior, ou **`duration+1`** quando `spellContext.getDelayedSpellEvent()!=null`. Registra o evento em `EventQueue.getServerInstance().addEvent`, e `spellContext.delay(delayEvent)`; pacote `PacketClientDelayEffect(duration,...)` é apenas visualização.
- **Limites/defaults:** custo base mana=0 e override de mana de ExtendTime=0; limite padrão do augment 20, portanto deslocamento máximo nominal `1<<20=1,048,576` ticks, sujeito à gramática/caps host. Valor longo exige performance e lifecycle de fila/servidor; não autoriza retenção de chunks ou tentativa de cast extra.
- **Perks:** uma execução agendada e sua retomada pertencem à mesma raiz Ars. Mastery/custo/cooldown não podem ser pagos duas vezes no retorno de evento; sem observador de `DelayedSpellEvent` seguro para o RPG, somente classificação/documentação.
- **Estado:** ✅ localização do source e IDs físicos; ⚠️ interleaving de contextos, config instalada, erros de validação e Survival/host QA em aberto; ⛔ hooks/adapters RPG não implementados ou testados. O Ars controla gramática, mana e retomadas.

## Certificação técnica estática — PERK-READY

**Conclusão: ✅ CATÁLOGO TÉCNICO ESTÁTICO (`PINNED_SOURCE_PLUS_SHA_EXACT_BINARY_IDENTITY`, 1.6.16); ⛔ HOOK MUTADOR NÃO VERIFICADO; ⚠️ QA FÍSICO NÃO TESTADO.** O ✅ cobre somente os sete eixos abaixo; não homologa mutação, config efetiva, execução real, universo integral do provider nem implementação na main.

- Artefato exato: `ars_controle-1.21.1-1.6.16.jar`, SHA-1 `795567371450debec83fe634fd0114c295f7da5a` (313828 bytes); host `ars_nouveau-1.21.1-5.13.1.jar`, SHA-1 `02782d071ee5fab3b5c4b8ced67b7e1748277dfd`.
- Source fixado: `Vonr/Ars-Controle@14c5f4770a9ec265491fb9a7ae1a60a2123dfbc0`.
- Identidade binária: [9 spell parts registrados no JAR](../EXACT-BINARY-GLYPHS-1.6.16.md) e [matriz de parâmetros](../PERK-ENGINEERING-MATRIX-1.6.16.md).

| Eixo exigido | Contrato verificado | Evidência / limite |
|---|---|---|
| Identidade | `ars_controle:glyph_precise_delay` (`EffectPreciseDelay`), efeito Tier II escola Manipulation; ID prefixado verificado no JAR. | [ID binário](../EXACT-BINARY-GLYPHS-1.6.16.md) |
| Comportamento | Sem conteúdo restante, não agenda; com resto, cria `DelayedSpellEvent` em `EventQueue.getServerInstance()` com duração `1 << ExtendTimeCount` (`+1` se já houver delayed event). | esta ficha |
| Parâmetros e escala | `duration=2^n` ticks, teto nominal `1<<20=1048576`; packet `PacketClientDelayEffect` é apresentação, não autoridade. | [matriz de engenharia](../PERK-ENGINEERING-MATRIX-1.6.16.md) |
| Alvo, área, duração | Retomada pertence à mesma cadeia Ars; sem alvo/área novos e sem autorização de retenção de chunks. | esta ficha |
| Custos e aprendizagem | Mana base 0, Scribe XP 55; receita `manipulation_essence` + `clock` + `comparator`; ExtendTime com mana override 0. | esta ficha |
| Integração e autoridade | Não cobrar segunda vez recurso/cooldown/Mastery/Arcane Danger na retomada; sem observador RPG seguro; NO_MUTATION. | [matriz de engenharia](../PERK-ENGINEERING-MATRIX-1.6.16.md) |
| Grau de validação | Source pinado + ID binário + javap 21 (`ishl`, `DelayedSpellEvent`, guarda `currentIndex>=size`); scheduler/host/QA pendentes. | [revalidação de source](../SOURCE-1.6.16-REVALIDATION.md) |

`mutating_hook = NOT_VERIFIED`; `physical_qa = NOT_TESTED`; `mutation = NO_MUTATION` (fail-closed).
