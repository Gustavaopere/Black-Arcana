# Summon Bangle — `ars_elemental:summon_bangle`

Ars Elemental `ars_elemental-1.21.1-0.7.12.1.jar` · SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21.

✅ `STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · fail-closed.

**Leitura funcional do código.** Bracelete de modificação de atributos ou estatísticas de cast, registrado por `ModItems`.

## Gatilho e fluxo nativo

`SummonBangles.getAttributeModifiers` pede em ADD_VALUE por ID do slot SUMMON_POWER +2. `DamageEvents.banglesSpecials` @0–515 em LivingIncomingDamageEvent consulta invocações do jogador na caixa ±30 X/Z e ±10 Y no centro do bloco do portador, atribui a vítima como alvo de Monster ou NeutralMob e solicita Speed 80/1 nas invocações.

## Parâmetros e condições

Requer Player atacante distinto da vítima, exclui invocação própria e usa as escolas de braceletes equipados no servidor, sem repetir a mesma. `ISchoolBangle.applyItemModifiers` não soma +2 pelo ramo de ausência de atributo, pois a escola está ligada no mapa de poder. A reação é anterior ao dano confirmado. [Consumidores](../HOST-CONSUMERS.md). N/A mana, projétil, recarga ou AOE próprios do equipamento.

`data/ars_elemental/recipe/summon_bangle.json` · `ars_nouveau:enchanting_apparatus`. Centro `ars_elemental:base_bangle`, pedestais 2 × `ars_nouveau:conjuration_essence` + `minecraft:bone` + `ars_nouveau:wilden_horn`. Source de fabricação `0`. `keepNbtOfReagent=false`.

## Estado e interoperabilidade

O host mantém pilha e estado do slot. A troca pode disparar recálculo, mas variação ambiental isolada não comprova atualização imediata. Atribuir o dano ao ataque original. A execução permanece no provider e no host. Valores observáveis são candidatos para desenho de perks. Sem contrato de escrita homologado, Black Arcana não replica o efeito e o RPG não concede Mastery por mera tentativa.

## Validação

[Origem, hashes e reprodução dos métodos](../ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md) · [Índice](../INDEX.md). Os valores correspondem ao código distribuído. Conferir configuração e datapacks após reload. QA futura deve comparar troca de slot e clima, equipamento repetido, dano cancelado e invocação própria.
