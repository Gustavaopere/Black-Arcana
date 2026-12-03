# Megido no publisher 5.1

**Contrato técnico estático** · `alshanex_familiars:megido` · `STATIC_TECHNICAL_CATALOG_ONLY`

A sonda verifica tamanho, SHA-1 e SHA-256 dos três JARs distribuídos. A identidade da cópia instalada segue pendente. [Ficha de Megido](spells/megido.md) · [Selo](EXACT-5.1-MEGIDO.json)

| JAR publisher | Arquivo | Bytes | SHA-1 | SHA-256 |
|---|---:|---:|---|---|
| Alshanex 5.1 | [9681347](https://www.curseforge.com/minecraft/mc-mods/alshanexs-familiars/files/9681347) | 27.068.800 | `063a3422929d55ff2d96f5a3b4822ef3d933ac8e` | `5044b0c905e73d3c986e395fa0e8c68eff509b4aba6e735c9639bb42d55d86d2` |
| Iron’s 3.16.4 | [9702219](https://www.curseforge.com/minecraft/mc-mods/irons-spells-n-spellbooks/files/9702219) | 13.900.016 | `6a3758ab1861176cebe5fb0b3b536a0b3f678213` | `c4db1ace9dc8b7440e53186c1f481d967af23a936abbcca372f6317cd354f9fd` |
| FamiliarsLib 2.1 | [9681334](https://www.curseforge.com/minecraft/mc-mods/familiarslib/files/9681334) | 817.995 | `01bc16e87f101c609e00c62d232470eb6eea1443` | `473ea6eafbdaa70b56c323667d055d6960cea3336deadf15df8d47e71d6ae10d` |

## Seleção inicial e geração

`PetSpellRegistry.<clinit> @50–60` instancia `MegidoSpell` e atribui `MEGIDO`. O construtor declara Lightning, raridade mínima UNCOMMON, nível máximo 10, cast `LONG` com preparo base de 10 ticks e cooldown de 20 s. A mana nominal parte de 25 e aumenta 7 por nível acima do primeiro, antes do multiplicador. `getDamage @0–6` devolve o resultado de `getSpellPower` diretamente. A admissão, os eventos, o débito e o cooldown passam pelo host. [Parâmetros e integração](spells/megido.md)

`checkPreCastConditions @5–9` passa alcance **30** e inflação **0,35** à sobrecarga de `Utils.preCastTargetHelper` que termina em `int, float`. O caminho ativa a checagem de blocos. O `RaycastBuilder` parte dos olhos na direção normalizada da mira, com clip `COLLIDER` e `Fluid.NONE`. O helper trata o primeiro passageiro do tipo `LivingEntity` de `PreventDismount`, um `LivingEntity` direto ou o pai elegível de uma `PartEntity`. Em `@205–214`, grava `TargetEntityCastData`, cujo campo `targetUUID` é consultado no `ServerLevel` por `onCast @2–35`. O callback usa a entidade recuperada por UUID. [Métodos pinados](EXACT-5.1-MEGIDO.json)

O laço de `onCast @38–223` tenta inserir oito `BallLightning` com o conjurador como owner e dano armazenado **0**. `getRadius` fornece **10** para o sorteio radial em XZ. O centro usado acrescenta metade da largura do alvo a X e Z, e a altura é sorteada entre o topo do alvo mais 1 e mais 4. O laço chama `setPos` e `setDamage`. A velocidade nominal 0,6 pertence ao getter do tipo de orb. Em `@226–273`, o cast tenta inserir um `MegidoEntity` com dano igual ao poder calculado, `range=15` e `maxConnections=Integer.MAX_VALUE`. Os dois retornos de `Level.addFreshEntity` são descartados, e o caminho comum chega a `AbstractSpell.onCast @285`. [Selo do cast](EXACT-5.1-MEGIDO.json)

## Cadeia e entidades

| Instância usada | Tipo registrado no Iron’s | Corpo e tamanho |
|---|---|---|
| `MegidoEntity` | `irons_spellbooks:chain_lightning` | O construtor de Megido usa o tipo emprestado em `@1–11`. A fábrica nativa `lambda$static$61` constrói `ChainLightning` e declara caixa 1 × 1 e tracking 64. Megido registra seu próprio owner, posição e vítima inicial. |
| `BallLightning` | `irons_spellbooks:ball_lightning` | `EntityRegistry.lambda$static$73` declara caixa 1,1 × 1,1 e tracking 64. O construtor do orb atribui owner e usa `noGravity`. |

`MegidoEntity.tick @1–37` usa `p = tickCount − 1` no servidor. A primeira visita usa a vítima inicial em `p=0`. O ramo `@132–230` permite um salto a cada 6 ticks enquanto `p<70`. Os valores de 6 a 66 dão **11 oportunidades de salto e até 12 visitas pelo relógio**, incluindo a primeira. Os saltos consultam `hits < maxConnections` e exigem distância² estritamente menor que `range²` após escolher um candidato. O primeiro ramo chama `doHurt` diretamente. O descarte herdado de `AbstractMagicProjectile.tick` usa `tickCount>300`. [Pivôs da cadeia](EXACT-5.1-MEGIDO.json)

`getClosestEntity @10–138` busca a instância elegível de LivingEntity mais próxima ao sair de um orb e sorteia outro orb se o primeiro conjunto ficar vazio. `getRandomBall @10–129` prioriza um orb aleatório ao sair de outro tipo de nó e usa a instância elegível de LivingEntity mais próxima como alternativa. Ambos consultam a caixa do nó inflada por `range` e excluem o próprio nó. `canHitEntity @0–46` verifica friendly fire, owner e elegibilidade herdada no ramo de `LivingEntity`. O ramo `BallLightning` aceita o tipo sem consultar seu owner. `lastVictims` guarda a sequência de visitas e fornece o último nó. Visitas repetidas permanecem possíveis no fluxo observado. [Pivôs e bootstraps](EXACT-5.1-MEGIDO.json)

`doHurt @0–44` incrementa `hits` em todas as visitas. Para um nó fora do tipo `BallLightning`, pede dano com a fonte de `CHAIN_LIGHTNING_SPELL`, a entidade Megido como fonte direta e o owner como causador. O método descarta o retorno e acrescenta o nó a `lastVictims`. A liquidação de dano segue as regras e os eventos do host. [Selo do dano](EXACT-5.1-MEGIDO.json)

`BallLightning.handleHitDetection @26–152` processa o clip de bloco e, quando ele retorna `MISS`, consulta candidatos com inflação **0,25** em torno da própria caixa. `canHitVictim @1–38` usa o UUID e a diferença de pelo menos 10 ticks do alvo para o reimpacto. `onHitEntity @23–72` pede supressão de knockback para `LivingEntity`, faz a solicitação com a fonte de `BALL_LIGHTNING_SPELL` e grava o tick independentemente do retorno de `applyDamage`. A fase do host que publica `SpellDamageEvent` recebe a solicitação com o dano armazenado pelo cast. [Selo do orb](EXACT-5.1-MEGIDO.json)

`BallLightning.tick @5–14` descarta com `tickCount>100`. `onHitBlock @16–140` inverte o componente de velocidade pelo eixo do impacto, incrementa `bounces` e pede descarte quando chega a 6. A superclasse pode encaminhar um impacto em escudo como `BlockHitResult` sintético. O limite desse contador corresponde às execuções do callback de bloco. [Pivôs de colisão](EXACT-5.1-MEGIDO.json)

## Familiar, estação e reprodução

`MagePetEntity.createAttackGoal @73–118` chama `setSingleUseSpell` primeiro para Lightning Bolt e depois para Megido. O setter do Iron’s grava um único slot com magia, delay e nível. A última configuração é Megido, com sorteio inclusivo de 400 a 500 ticks e conversão dos limites de qualidade para inteiros. Os valores padrão da FamiliarsLib chegam como nível solicitado 0 nesse caminho. `getCompendiumSpells @77–96` inclui as duas magias. O estado de uso pertence à instância do goal. [Ficha de Megido](spells/megido.md)

`station_only_roll` inclui `alshanex_familiars:megido` no publisher 5.1. O consumidor compartilhado de Ice Chamber considera integrantes ativos dessa tag na estação e aplica as condições de raridade e sorteio. A obtenção pelo jogador segue pendente de teste no modpack. [Rota da estação](EXACT-5.1-ICE-CHAMBER.md#rota-de-obtenção-e-reprodução)

Execute da raiz do repositório com Python 3 e `javap` do Java 21. Use os três JARs da tabela e confira o resultado com o JSON versionado. [Sonda de Megido](../../../../docs/qa/alshanex_51_megido.py) · [Selo](EXACT-5.1-MEGIDO.json)

```bash
python3 docs/qa/alshanex_51_megido.py \
  --alshanex alshanex.jar --irons irons.jar --familiarslib familiarslib.jar --verify
```

`mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `perk_certification=NOT_CERTIFIED` · `mutation=NO_MUTATION`. A recuperação de alvo após movimento ou descarregamento, a contagem de entidades inseridas, as relações de owner em múltiplos casts, o dano aceito, o cast da IA e a atribuição sem duplicidade para Mastery seguem pendentes de QA. [Inventário publisher 5.1](PUBLISHER-5.1-INVENTORY.md)
