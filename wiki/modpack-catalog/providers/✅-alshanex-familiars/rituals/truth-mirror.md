# Truth Mirror

**✅ Contrato técnico estático do altar manual** · Alshanex’s Familiars 5.1 · `STATIC_TECHNICAL_CATALOG_ONLY` · `SHA_EXACT_BINARY_BEHAVIOR`

O guia chama o item de **Mirror of Truth** e indica seu uso para revelar um Illusionist disfarçado de familiar. O altar fabrica o espelho a partir do Visibility Ring do Iron’s. A revelação é uma interação posterior. [Contrato do altar 5.1](../EXACT-5.1-RITUAL-ALTAR.md)

| Campo | Declaração da receita |
|---|---|
| ID | `alshanex_familiars:ritual_recipes/truth_mirror` |
| Recurso | `data/alshanex_familiars/recipe/ritual_recipes/truth_mirror.json` |
| Tipo | `alshanex_familiars:ritual_recipe` |
| Núcleo | `irons_spellbooks:visibility_ring` |
| Saída | `alshanex_familiars:truth_mirror`. O recurso declara apenas o ID e a contagem vem do codec de `ItemStack`. |
| Partícula | `minecraft:enchanted_hit` |
| SHA-256 do JSON | `b5c16686aa5b853955eb832be74fa5ae0beb2f3801f7742f6b31ee3ef9a7acff` |

| Periférico na ordem do JSON | `count` | `consume` |
|---|---:|---|
| `minecraft:gold_ingot` | 1 | `true` |
| `irons_spellbooks:mithril_ingot` | 1 | `true` |
| `irons_spellbooks:shriving_stone` | 1 | `true` |
| `irons_spellbooks:divine_pearl` | 1 | `true` |

## Execução no altar manual

`RitualHelper.getSurroundingPedestals` consulta quatro estátuas na mesma altura do núcleo, a dois blocos nas direções cardeais. Os quatro ingredientes distintos podem trocar de posição entre elas. O matching usa cópias das pilhas. Na conclusão, o débito limpa as quatro pilhas periféricas e `completeRitual` instala a saída montada no lugar do anel.

A fabricação exige **100 ticks processados com a receita válida**. A perda de validade zera o contador. O núcleo persiste a pilha, as flags e o contador em NBT. O alvo desse fluxo é o inventário de bloco. Os custos da montagem são o anel e os quatro periféricos. [Geometria, relógio e persistência](../EXACT-5.1-RITUAL-ALTAR.md)

## Revelação, alvo e desgaste

`ItemRegistry.<clinit> @887–898` vincula `TRUTH_MIRROR` ao construtor do item. `TruthMirror.<init> @8–19` declara raridade `EPIC`, pilha máxima 1 e **durabilidade 3**. `interactLivingEntity @0–32` exige a classe `AbstractSpellCastingPet` e execução no servidor antes de ler a flag de impostor. Nos casos que passam, os ramos de revelação dependem dessa flag e de `getSummoner()`.

- **Invocador resolvido como nulo.** Em `@35–230`, cria um Illusionist na posição e no yaw do alvo. A criação usa os valores padrão da nova entidade para os campos que o outro ramo copia. O resolvedor trabalha com cache e UUID, então o retorno nulo deixa em aberto o estado de dono persistido.
- **Invocador resolvido.** Em `@233–242`, `LivingEntity.is` compara o invocador com o jogador da interação. No ramo aceito, `@268–315` copia os acumulados de armadura, vida e fúria, estado de bloqueio e UUID de dono. Em seguida copia posição e yaw. O setter de dono grava o UUID em dados sincronizados.

Os dois ramos pedem a inserção da nova entidade, descartam o retorno de `addFreshEntity` e pedem a remoção do alvo original com `DISCARDED`. A apresentação inclui 25 partículas `POOF` e uma Blastwave de Evocation com parâmetro 2. A tentativa de inserção, a remoção e os efeitos visuais são chamadas distintas.

A execução servidor que passa pelo gate inicial alcança `hurtAndBreak(1, jogador, MAINHAND) @488` e retorna `SUCCESS @491`. Isso inclui o familiar sem flag de impostor e o ramo de invocador resolvido cuja comparação falha. A classe incompatível ou o lado cliente seguem a `FAIL @495`. O código comprova a solicitação de desgaste. O débito efetivo, mão secundária e transição do familiar no registro continuam em QA. [Selo 5.1](../EXACT-5.1-RITUAL-ALTAR.json)

## Illusionist, avanço e integração

A fábrica `EntityRegistry.<clinit> @110–120` registra `alshanex_familiars:illusionist_pet` com dimensões 1,0 × 1,0 e parâmetro bruto de rastreamento 64. `CommonSetup.onAttributeCreate @115–130` associa os atributos declarados de vida 30, ataque 3, knockback 0, `FOLLOW_RANGE` 24 e movimento 0,30. A troca pede avanço para `ServerPlayer` com o critério `familiarslib:illusionist_reveal`. O recurso do avanço **Impostor!** declara recompensa de **50 XP**. A recompensa pertence ao avanço e a chamada ao critério sucede a tentativa de inserir o novo familiar.

Para integração, a conclusão do altar, a solicitação de desgaste, o critério de avanço e a troca efetiva de entidade têm gatilhos próprios. O certificado cobre a execução estática do altar manual e do consumidor nativo. Automator, compatibilidade de autorização, persistência do dono e aceitação de spawn em jogo seguem pendentes. `installed_artifact_identity=NOT_VERIFIED` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `perk_certification=NOT_CERTIFIED` · `NO_MUTATION`. [Relatório e reprodução](../EXACT-5.1-RITUAL-ALTAR.md)

## Evidência histórica

O recurso da receita e a classe `TruthMirror` preservam o SHA-256 da 4.0.3. A classe tem hash `19f0507b24940eb971ee495ad831b87ae80fe3e810d00b099641c196027154d3`. O selo 5.1 verifica novamente os registros e consumidores da versão atual. O relatório 4.0.3 registra o uso histórico e o relógio do altar que pausava ao perder um periférico com o centro elegível. [Espelho na 4.0.3](../EXACT-4.0.3-REMAINING-RITUALS.md#truth-mirror) · [Altar histórico](../EXACT-4.0.3-ARCHMAGE-RITUAL.md)

## Origem observada da flag de impostor — replay 48068088508

`HunterPetEntity.<init>(EntityType,Level)V` (Code SHA-256 `2c3c599bdf8d5378098b5a8c5d3b641a15b56da62c90b52aafa70a522ac6d525`) chama setRandomImpostor @7. A biblioteca 2.1, `AbstractSpellCastingPet.setRandomImpostor()V`, Code SHA-256 `6d69604496c196f5be4cd3ee0560fa35ad65c91fe0b3fafe8592956405b60c3e`, cria java.util.Random e verifica nextFloat <= 0,1d @8–17; no ramo aceito chama setIsImpostor(true) @25 e, se getIsImpostor retornar true, solicita adicionar StealItemsWhenNotWatchedGoal na prioridade 3, raio 3 @38–54. Getter e setter usam o accessor sincronizado DATA_IMPOSTOR. O método não limpa a flag no ramo negativo. A chance é da tentativa desse método, não prevalência final no mundo; não presumir incidência idêntica em todos os tipos ou caminhos de spawn. A revelação pelo espelho continua separada do furto e da criação de familiar. [Consumidor do furto](../systems/illusionist-item-stealing.md) · [Replay aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48068088508/job/147483326258). Sem hook mutador ou QA física.

O censo complementar dos 13 construtores no [Replay 48102643856/job 147605795650](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48102643856/job/147605795650) confirma chamadas diretas a setRandomImpostor apenas em DruidPetEntity.<init> @36 (Code SHA-256 ebbc0628ff5f3d3e002602afe89255dd4fe463be8f1c509f367b674127e45f7b), Hunter e Mage @7 (mesmo Code SHA-256 2c3c599bdf8d5378098b5a8c5d3b641a15b56da62c90b52aafa70a522ac6d525). Outros construtores não chamam diretamente o método. Shards legados que gravam false após a construção podem modificar a flag, portanto a chance inicial não demonstra prevalência em cada forma de obtenção. Não presumir remoção do goal já registrado a partir de alteração da flag isolada.
