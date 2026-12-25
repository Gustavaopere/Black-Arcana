# Wraith — `ars_elemental:wraith_familiar`

Ars Elemental `ars_elemental-1.21.1-0.7.12.1.jar` · SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21.

✅ `STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · fail-closed.

**Leitura funcional do código.** Companheiro de Necromancy que modifica a montagem do feitiço de seu dono.

## Gatilho e fluxo nativo

`ArsNouveauRegistry.registerFamiliars` @33 instancia `WraithHolder`. O predicado `lambda$new$0` reconhece `WraithEntity` no vínculo. `getSummonEntity(Level,CompoundTag)` cria `WraithFamiliar` e entrega `setTagData`. `onModifier(SpellModifierEvent)` @1–48 exige familiar vivo, dono presente igual ao caster e parte da escola Necromancy. Solicita `builder.addDamageModifier(2.0)` por chamada. Em Ars Nouveau 5.14.0, `FamiliarEvents.spellResolveEvent` e `modifierEvent` estão ambos anotados com `SubscribeEvent` para esse mesmo tipo e despacham `ISpellCastListener.onModifier` @45. Há duas chamadas potenciais. Não presumir +4 de dano líquido. `calcEvent` despacha `onCostCalc` separadamente.

## Parâmetros e condições

A classe não implementa desconto em `onCostCalc`.

`mobInteract` @1–54 no servidor e com o dono consome 1 Totem of Undying salvo materiais infinitos e grava `TOTEM=true` mesmo se já estava ativo. A carga é booleana e sincronizada, padrão falso, com leitura e escrita NBT `hasTotem`. `Events.DeathEvent` @1–8 chama `totemEvent` e sai se cancelado. Para morte de Player, a lambda @1–45 exige Wraith do mesmo dono com carga. O primeiro elegível usa `useTotem` @1–78, põe a vida em 1, remove efeitos, solicita Regeneration 900/1, Absorption 100/1 e Fire Resistance 800/0, emite evento 35, limpa a carga e solicita cancelamento da morte @55. A aceitação final depende do restante da cadeia.

Sem uma receita homônima de item nesta entrada. A presença no registro não garante obtenção em Survival.

## Estado e interoperabilidade

`FamiliarEvents.getFamiliars` exclui removidos, encerrados ou sem owner. `maxManaCalc` @34–74 soma ao dono a reserva do familiar vivo (`FamiliarEntity.manaReserveModifier` inicial 0,15). Alvo e alcance do ataque pertencem à parte resolvida. N/A raio ou projétil próprios do bônus. Observar a instância ativa e o builder por parte, sem confundir reserva, desconto e acerto. A execução permanece no provider e no host. Valores observáveis são candidatos para desenho de perks. Sem contrato de escrita homologado, Black Arcana não replica o efeito e o RPG não concede Mastery por mera tentativa.

## Validação

[Origem, hashes e reprodução dos métodos](../ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md) · [Índice](../INDEX.md). Os valores correspondem ao código distribuído. Conferir configuração e datapacks após reload. QA futura deve empilhamento de totens, morte, descarregamento e restauração da carga e número de chamadas por evento.
