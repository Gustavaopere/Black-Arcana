# Lesser Air Focus — `ars_elemental:lesser_air_focus`

Ars Elemental `ars_elemental-1.21.1-0.7.12.1.jar` · SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21.

✅ `STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · fail-closed.

**Leitura funcional do código.** Foco menor na tag `curios:an_focus` para air.

## Gatilho e fluxo nativo

`ModItems` → `ElementalFocus.applyItemModifiers`. Se a parte pertence a ELEMENTAL, soma amplificação +1 na escola ou −1 em outra, pelos campos `air_focus_buff` e `air_focus_debuff`. Fora de ELEMENTAL não modifica o builder. `canWalkOnPowderedSnow` reconhece a escola Air.

## Parâmetros e condições

`Events.focusDiscount` com primeiro foco elegível pela ordem de busca, na presença de parte da escola, altera o custo para `int(atual − Spell.getCost() × 0,15)`. A fração é configurável em [0, 0,99]. Nem toda alteração de amplificação vira dano. [Mãos, Curios, condições de dano, montaria e lobo](../HOST-CONSUMERS.md) · [variantes de glifo](../FOCUS-VARIANTS.md).

`data/ars_elemental/recipe/lesser_air_focus.json` · `ars_nouveau:imbuement`. Centro `minecraft:amethyst_shard`, pedestais 3 × `ars_nouveau:air_essence` + 3 × `minecraft:gold_ingot`. Source de fabricação `5000`.

## Estado e interoperabilidade

N/A disparo, alvo e recarga próprios. Usar o caster original, a vítima e o owner da invocação nos respectivos eventos. Retirar o foco não cancela retroativamente um pedido de status já aceito. Os consumidores podem depender de habilitação do host. A execução permanece no provider e no host. Valores observáveis são candidatos para desenho de perks. Sem contrato de escrita homologado, Black Arcana não replica o efeito e o RPG não concede Mastery por mera tentativa.

## Validação

[Origem, hashes e reprodução dos métodos](../ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md) · [Índice](../INDEX.md). Os valores correspondem ao código distribuído. Conferir configuração e datapacks após reload. QA futura deve comparar primeira mão, segunda mão, Curio, parte de outra escola, custo fracionário e remoção.
