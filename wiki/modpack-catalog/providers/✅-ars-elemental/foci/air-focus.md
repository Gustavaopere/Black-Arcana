# Air Focus — `ars_elemental:air_focus`

Ars Elemental `ars_elemental-1.21.1-0.7.12.1.jar` · SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21.

✅ `STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · fail-closed.

**Leitura funcional do código.** Foco maior na tag `curios:an_focus` para air.

## Gatilho e fluxo nativo

`ModItems` → `GreaterElementalFocus.applyItemModifiers`. Se a parte pertence à escola, soma `2 × air_focus_buff`, padrão +2 de amplificação. Não aplica malus nos outros casos. `curioTick` @0–504 exige jogador no servidor, `regen_bonus` ligado e `tickCount % 20 == 0`. Com Shocked pede Mana Regen e Spell Damage 60 ticks, amplificador 1. Senão, Y > 200 dá Mana Regen 120/0. `canWalkOnPowderedSnow` reconhece a escola Air.

## Parâmetros e condições

`Events.focusDiscount` com primeiro foco elegível pela ordem de busca, na presença de parte da escola, altera o custo para `int(atual − Spell.getCost() × 0,25)`. A fração é configurável em [0, 0,99]. Nem toda alteração de amplificação vira dano. [Mãos, Curios, condições de dano, montaria e lobo](../HOST-CONSUMERS.md) · [variantes de glifo](../FOCUS-VARIANTS.md).

`data/ars_elemental/recipe/air_focus.json` · `ars_nouveau:enchanting_apparatus`. Centro `ars_elemental:lesser_air_focus`, pedestais `ars_elemental:mark_of_mastery`. Source de fabricação `5000`. `keepNbtOfReagent=true`.

## Estado e interoperabilidade

N/A disparo, alvo e recarga próprios. Usar o caster original, a vítima e o owner da invocação nos respectivos eventos. Retirar o foco não cancela retroativamente um pedido de status já aceito. Os consumidores podem depender de habilitação do host. A execução permanece no provider e no host. Valores observáveis são candidatos para desenho de perks. Sem contrato de escrita homologado, Black Arcana não replica o efeito e o RPG não concede Mastery por mera tentativa.

## Validação

[Origem, hashes e reprodução dos métodos](../ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md) · [Índice](../INDEX.md). Os valores correspondem ao código distribuído. Conferir configuração e datapacks após reload. QA futura deve comparar primeira mão, segunda mão, Curio, parte de outra escola, custo fracionário e remoção.
