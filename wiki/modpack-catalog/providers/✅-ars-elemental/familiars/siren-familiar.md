# Siren — `ars_elemental:siren_familiar`

Ars Elemental `ars_elemental-1.21.1-0.7.12.1.jar` · SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21.

✅ `STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · fail-closed.

**Leitura funcional do código.** Companheiro de Water que modifica a montagem do feitiço de seu dono.

## Gatilho e fluxo nativo

`ArsNouveauRegistry.registerFamiliars` @0 instancia `MermaidHolder`. O predicado `lambda$new$0` reconhece `MermaidEntity` no vínculo. `getSummonEntity(Level,CompoundTag)` cria `MermaidFamiliar` e entrega `setTagData`. `onModifier(SpellModifierEvent)` @1–48 exige familiar vivo, dono presente igual ao caster e parte da escola Water. Solicita `builder.addDamageModifier(2.0)` por chamada. Em Ars Nouveau 5.14.0, `FamiliarEvents.spellResolveEvent` e `modifierEvent` estão ambos anotados com `SubscribeEvent` para esse mesmo tipo e despacham `ISpellCastListener.onModifier` @45. Há duas chamadas potenciais. Não presumir +4 de dano líquido. `calcEvent` despacha `onCostCalc` separadamente.

## Parâmetros e condições

A classe não implementa desconto em `onCostCalc`.

`tick` @5–87 no servidor, com o familiar dentro da água, dono disponível e `gameTime % 60 == 0`, pede Dolphin’s Grace de 600 ticks, amplificador 1, para ambos. `canDrownInFluidType` devolve falso. `interactAt` @1–64 só processa cor na mão principal do servidor e consome uma unidade na mudança. O ramo de nome `jeb_` muda a cor em intervalos de 10 ticks.

Sem uma receita homônima de item nesta entrada. A presença no registro não garante obtenção em Survival.

## Estado e interoperabilidade

`FamiliarEvents.getFamiliars` exclui removidos, encerrados ou sem owner. `maxManaCalc` @34–74 soma ao dono a reserva do familiar vivo (`FamiliarEntity.manaReserveModifier` inicial 0,15). Alvo e alcance do ataque pertencem à parte resolvida. N/A raio ou projétil próprios do bônus. Observar a instância ativa e o builder por parte, sem confundir reserva, desconto e acerto. A execução permanece no provider e no host. Valores observáveis são candidatos para desenho de perks. Sem contrato de escrita homologado, Black Arcana não replica o efeito e o RPG não concede Mastery por mera tentativa.

## Validação

[Origem, hashes e reprodução dos métodos](../ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md) · [Índice](../INDEX.md). Os valores correspondem ao código distribuído. Conferir configuração e datapacks após reload. QA futura deve água e chuva com o dono fora da água e número de chamadas por evento.
