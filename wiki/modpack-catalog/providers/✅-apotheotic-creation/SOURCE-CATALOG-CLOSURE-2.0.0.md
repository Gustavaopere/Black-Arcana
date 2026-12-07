# Apotheotic Creation 2.0.0 — fechamento do universo Level 2

## Escopo e revisão

A lacuna material da main após o PR histórico [#161](https://github.com/Gustavaopere/Black-Arcana/pull/161) é a ausência das duas fichas individuais e certificados de filtragem. Este ciclo complementa o fechamento agregado, sem repetir a investigação válida. Base Black Arcana `bbb2d2d99503dfd5dd4ac90088e62434b441f266`; [modlist vigente fixada](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/d487474675ac20a6fd11491c9e26fc1a031302e0/PROJECT-INSTRUCTIONS/modlist/modlist.md), linha física #031, versão 2.0.0. Dossiê da categoria Automation + Create + Storage + Utility & QoL, blob `7c2f24ee755a980b3b716d430c5d469325ef02dc`, registra SHA-1 físico histórico `6bbb91aea834941b47a6af3318b091f64e4375ab`. JAR publicado CF 956637/8391265, mesmo basename/versão. Não houve novo download nem cálculo SHA-256; igualdade física vs publisher e equivalência binária com source não demonstradas. A página CF não pôde ser reaberta na sessão; reaproveitada proveniência do PR #161.

## Universo comprovado da fonte oficial fixada

Repositório `maxpowa/ApotheoticCreation`, commit `ed56ccf54e1be132c983c524597300e852098840`, tree `5c5d51ef69b5f0f50d398d7f0479b8ca83894f7d` reconsultada recursivamente: `truncated=false`. Único Java `src/main/java/us/maxpowa/apc/ApotheoticCreation.java` (blob `60513b00c0e24ee2d04af6594c9082ae9cfd4c0b`); recursos: metadata NeoForge, tradução Create e pack.mcmeta. As duas chamadas `RegisterEvent.register` na única classe de entrada, sob a mesma guarda de chave Create, registram exatamente dois tipos de atributo de item:
 
| ID | Ficha individual | Categoria |
|---|---|---|
| apotheoticcreation:affix | [affix.md](affix.md) | filtro de presença |
| apotheoticcreation:rarity | [rarity.md](rarity.md) | filtro de identidade de raridade |

São dois objetos independentes de suporte, zero novas ações mágicas/casts, zero novos affixes/rarities, nenhuma magia, ritual, status, entidade, item de combate, buff de máquina, gem, socket, mixin, payload independente ou persistência própria observada no pin. Classes Type, codecs e callbacks são componentes dos dois objetos, não objetos adicionais. Não contar os valores dinâmicos de Apotheosis, filtros/máquinas do Create ou seu roteamento como conteúdo deste provider. Sem registros condicionais adicionais no Java. O denominador de contratos passa do recorte sem fichas (0/0 não determinado) para 2; o denominador de magias não muda.

## Reprodução read-only

```sh
git clone https://github.com/maxpowa/ApotheoticCreation.git
cd ApotheoticCreation
git checkout --detach ed56ccf54e1be132c983c524597300e852098840
git rev-parse HEAD HEAD^{tree}
git ls-tree -r HEAD
git hash-object src/main/java/us/maxpowa/apc/ApotheoticCreation.java
git show HEAD:src/main/java/us/maxpowa/apc/ApotheoticCreation.java
git show HEAD:gradle.properties
git show HEAD:src/main/resources/META-INF/neoforge.mods.toml
```

A árvore e o conteúdo Java foram reconsultados via GitHub API nesta sessão; comandos acima são reprodução, não alegação de execução local. Ver [evidência histórica](EVIDENCE-AND-PROVENANCE.md). Grau aceito pelas regras do catálogo: `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`; a identidade histórica do JAR é proveniência de versão, não prova bytecode. Fechamento estático do universo source-pinned, sem promoção de hooks, runtime, QA, config, composição de filtros do host ou paridade de fonte com JAR. `NO_MUTATION`, `NOT_VERIFIED` e `NOT_TESTED` preservados.

## Continuidade

ChatGPT, ciclo Level 2, título sugerido CATÁLOGO - 1 APOTHEOTIC CREATION. Branch `catalog/provider/apotheotic-creation`. Dois contratos estáticos source-pinned publicados em um lote; 0/2 certificados na base main, 2/2 candidatos nesta branch. Próximo passo: gates do PR sobre HEAD efetivo e reconciliação com main antes de merge. Não declarar integrado antes de confirmação.
