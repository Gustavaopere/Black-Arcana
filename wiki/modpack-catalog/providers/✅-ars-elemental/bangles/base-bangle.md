# Base Bangle — `ars_elemental:base_bangle`

Ars Elemental `ars_elemental-1.21.1-0.7.12.1.jar` · SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21.

✅ `STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · fail-closed.

**Leitura funcional do código.** Bracelete de modificação de atributos ou estatísticas de cast, registrado por `ModItems`.

## Gatilho e fluxo nativo

`BaseBangle.applyItemModifiers` @0–21 usa `Level.getRandom().nextBoolean()` por avaliação. Se verdadeiro, soma 2 ao modificador de dano. Sem filtro de escola ou alvo nesse ramo.

## Parâmetros e condições

Probabilidade nominal de 1/2. O efeito precisa consumir o modificador para alterar o dano. O bracelete básico implementa `ISpellModifierItem` sem fornecer uma escola ao listener de braceletes. [Consumidores](../HOST-CONSUMERS.md). N/A mana, projétil, recarga ou AOE próprios do equipamento.

`data/ars_elemental/recipe/base_bangle.json` · `ars_nouveau:enchanting_apparatus`. Centro `ars_nouveau:ring_of_potential`, pedestais `#c:storage_blocks/source` + 2 × `minecraft:gold_block` + `minecraft:end_crystal`. Source de fabricação `0`. `keepNbtOfReagent=false`.

## Estado e interoperabilidade

O host mantém pilha e estado do slot. A troca pode disparar recálculo, mas variação ambiental isolada não comprova atualização imediata. Atribuir o dano ao ataque original. A execução permanece no provider e no host. Valores observáveis são candidatos para desenho de perks. Sem contrato de escrita homologado, Black Arcana não replica o efeito e o RPG não concede Mastery por mera tentativa.

## Validação

[Origem, hashes e reprodução dos métodos](../ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md) · [Índice](../INDEX.md). Os valores correspondem ao código distribuído. Conferir configuração e datapacks após reload. QA futura deve comparar troca de slot e clima, equipamento repetido, dano cancelado e invocação própria.
