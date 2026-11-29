# Alex's Caves Continued — radioactive block suppliers and exact resource attribution

**Escopo parcial, NO_MUTATION / NOT_CERTIFIED / NOT_TESTED.** Base main cef700523ac1e81476851d62966146fa22ec0c24, modlist sibling 18144e8318978b8904b584b80b4ddd630f22f8f0, #019 Alex's Caves Continued 1.0.10 e #001 NeoForge 21.1.250. Publisher SHA-256 36ae0a3cbd028df466a37c671ba2fdf021c060ca1c9c32e9f2e95bffae0e7c, 75.279.314 bytes; sem novo dump físico instalado.

## Evidência já aproveitada nas quatro fichas

- [Block Of Uranium](items/block-of-uranium.md): compressão e descompressão 9:1, loot, tags distintas.
- [Radrock Uranium Ore](items/radrock-uranium-ore.md): Silk Touch, Fortune, smelting/blasting, worldgen declarativo.
- [Unrefined Waste](items/unrefined-waste.md): receitas de transformação e custo distinto de exposição.
- [Waste Drum](items/waste-drum.md): fronteira oficial de destruição, nuvem e persistência; modelo float32 reproduzido localmente com struct.pack/unpack (2F e -2F/12000; 9001 reduções até <0.5F). Não implica execução no jogo.

Evidência: [replay suplementar](https://github.com/Gustavaopere/Black-Arcana/actions/runs/45793839880/job/139819307102) e [prova nativa](EXACT-RADIOACTIVE-ITEMS-1.0.10.md), [engine](EXACT-DESTROYED-ITEM-ENGINE-REFERENCE-21.1.250.json), [nuvem](EXACT-FOUR-ITEMS-DOWNSTREAM-21.1.250.md), [geometria](EXACT-INK-BOMB-IMPACT-21.1.250.md). Não transportar as propriedades do bloco colocado por analogia.

## Gate adicional

[Sonda](../../../../docs/qa/alexscaves_1010_block_resource_attribution_probe.py) valida o classfile do registry e os cinco offsets por identidade já comprovados. Resolve os handles dos quatro suppliers reais (não adivinha classes pelo ID), projeta propriedades de item, factory e owners nativos alcançados, classifica declarações sem Code e corpos deferred, e percorre o roster para localizar referências aos quatro campos de bloco. A seguir, atribui caminhos de JSON por ID completo dos quatro blocos e seis itens de alimento/essência; distingue IDs literais (contexto de registry obrigatório) de referências potenciais a tags de item ou bloco, inclusive ciclos e entradas opcionais. Não confundir nome igual em item/block/worldgen. Não afirmar completude de consumidores dinâmicos, reflexão, scripts, datapacks externos ou execução transformada.

[Workflow](../../../../.github/workflows/alexscaves-1010-block-resource-attribution.yml) compila, roda seis checks sintéticos, verifica SHA-exato e exige dois relatórios idênticos. Primeira execução e interpretação pendentes; sem promover ledger. Próxima decisão por identidade depende do resultado, não do sucesso do parser isolado. Não são novos casts, hooks ou QA física.

## RED e correção

Run [45896635692](https://github.com/Gustavaopere/Black-Arcana/actions/runs/45896635692), job 140172036133: compilação e checks iniciais passaram, mas a extração real falhou com KeyError new_sites. A função projection usa type_operands com opcode new e owner resolvido, não new_sites. Corrigido o consumidor desse schema e acrescentada regressão sintética que distingue new de checkcast. O segundo workflow falhou independentemente com HTTP 429 na resolução de Gson 2.10.1 pelo Maven (job 140173897484); não alterar dependências ou gates. A nova CI deve provar GREEN. Base reconciliada 9e206b0c00e7da34642f90db1cb37f1a8f8792dd. Nenhuma promoção de contrato.

## GREEN, atribuição por identidade e decisão individual

Run [45903382213](https://github.com/Gustavaopere/Black-Arcana/actions/runs/45903382213), job 140194260474: sete checks, dois relatórios byte-idênticos (227057 bytes, SHA-256 `9708b284726f23dded9e4ad5268296f5ae437bd7aa115ea1bf62e7bc0abdd7a2`), seis owners nativos, 31 métodos projetados, nenhum deferred, 23 sites de referência de campo, 1563 JSONs examinados, 50 arquivos de recursos com 65 ocorrências atribuídas. O [selo por identidade](EXACT-BLOCK-RESOURCE-ATTRIBUTION-SEAL-1.0.10.json) registra as dez fichas sem confundir registries. Referências alimentares vêm do relatório nativo SHA-256 `6c8e0c98af51b60fe40d3bd0b326fb909525f1780b2086740748e158b6bd20ea` (765144 bytes; [run 45796533259](https://github.com/Gustavaopere/Black-Arcana/actions/runs/45796533259), job 139828495853), com replay final obrigatório. A fronteira vanilla de saúde é [job 139828496659](https://github.com/Gustavaopere/Black-Arcana/actions/runs/45796533259/job/139828496659); pipeline distribuído de alimentação: [job 138746986320](https://github.com/Gustavaopere/Black-Arcana/actions/runs/45479066017/job/138746986320) (SHA-256 `ac206f62678acd71876df7df3321eb16ee51832a15325515bf23db71bc566464`).

**Candidatos a certificado individual (sete eixos):** Green Soylent e Slam. Classe RadiationRemovingFoodItem, seis métodos, `finishUsingItem` SHA-256 `550d0a5d6b4b79d401fbde187bc6e83f1467035d88784d44135bce79f6d9ec50`. Cura condicional do consumidor irradiado: `min(maxHealth, health + ceil(1.5F * nutrition + 1))`; Green Soylent +6 HP (nutrição 3), Slam +7 HP (nutrição 4). Slam também declara Strength 400 ticks, amp 0, probabilidade 1. Não remove Irradiated. Native override usa setHealth antes do finish herdado, sem guarda explícita de lado. A autorização do evento Finish não deve ser presumida antes da chamada; não duplicar cura, consumo, custo ou Mastery. Não certifica aceitação física, hook mutador ou dano vanilla de Strength. Custos herdados do pipeline de alimentação, não há débito independente de mana/durabilidade/cooldown.

**Oito fichas continuam parciais:** os quatro blocos (consumidores e fronteiras de colocação/queda/destruição), Spelunkie, Jelly Bean e as duas essências (consumidores específicos e proveniência). Unrefined Waste em contato com LivingEntity fora da tag de resistência reduz vx/vz por fator 0.9, preserva vy e solicita Irradiated 4000 ticks amp 0; não transportar para o item carregado. Radrock tem XP condicionado ao Silk Touch e nenhuma aura de contato no owner projetado; Waste Drum diferencia bloco colocado de destruição de item. Zero ocorrências literais de Licowitch Radiant Essence no recorte JSON não significa ausência de uso ritual. Provider OPEN. NO_MUTATION. QA física NOT_TESTED.

O ledger candidato avança de 142 a 144 contratos em 184 fichas observadas (40 restantes), sem declarar universo integral. Validação final deve reproduzir ambos os relatórios e o selo de recursos/consumidores.

## Reconciliação com a main — 2026-11-28

Base `081afc2ae81747352fb2b85b5ccdf6b965c9648c`: 148/184 contratos estáticos observados, 45/81 itens, 346/2497 contratos globais. Este PR preserva as certificações posteriores e acrescenta somente Green Soylent e Slam ao ledger candidato: 150/184, 47/81 itens e 348/2497 globais. Os demais oito itens continuam parciais. Denominadores inalterados; zero novas raízes. O checkpoint 142→144 acima é histórico, não o estado atual. Nova CI obrigatória no HEAD reconciliado; NO_MUTATION, hooks NOT_VERIFIED, QA NOT_TESTED.

## Consolidação — 2026-11-28

Base atual `ba3b4f39e7f1c13156721c84263bf226eee6cd67` incorpora dez contratos Lightning de Apprentice Codex; preservados no ledger. Lote #1247 de três Ice Cream Scoops incorporado sem sobreposição de arquivos específicos, com commits de prova e ferramenta/workflow preservados na ancestralidade do merge (HEAD fonte `960fa33068dc437333a48b0a6506426744c367b9`). Candidato consolidado #1240: cinco certificados sobre a main, 153/184 no provider, 50/81 itens, 361/2497 globais. Checkpoint anterior permanece histórico. Sem mudança de universo. CI anterior passou Gradle test, mas diff check identificou espaço final em waste-drum.md, corrigido nesta consolidação. Gates finais obrigatórios.

## Continuação direcionada — quatro identidades pendentes

Base main `b6760ca80ca32b072f19f4ee01bf1324cb0649ea`. Reutilização do censo de recursos e de Fieldrefs do mesmo SHA-exato. O novo modo opcional `--support-output` no auditor existente preserva integralmente o relatório selado e seu validador anterior. O mesmo workflow coleta apenas JSONs já atribuídos a Block of Uranium, Licowitch Radiant Essence, Radiant Essence e Radrock Uranium Ore, localiza os dois campos de tag pela literal e putstatic do ACTagRegistry e seleciona os corpos que referenciam esses campos ou métodos de witch/want/fill do Crucible fora do próprio block entity e da apresentação cliente. Os resultados deferred não equivalem a ausência de consumidores. Coleta e interpretação ainda pendentes, nenhuma promoção das quatro fichas, sem novo schema obrigatório ou novo workflow. A prova remota é necessária porque o download local falhou na resolução DNS de edge.forgecdn.net. Não presumir condições de loot, alcance de Gloomoth, efeito do roubo nem origem de oferenda antes da saída. `NO_MUTATION / NOT_TESTED`.

## Resultado da continuação direcionada — quatro contratos candidatos

[Run 46220971645/job 141215355836](https://github.com/Gustavaopere/Black-Arcana/actions/runs/46220971645/job/141215355836), HEAD `6e0307382dd26e9785b40850833719aea8f2787b`, success; CI 80/80 no HEAD. Dois replays byte-idênticos de 343.612 bytes SHA-256 `0bdc6f320e938f493064c6f1fa9012f1678fd8a1df2ef2530c565809d8613b5b`. O relatório original permanece 227.057 bytes SHA-256 `9708b284726f23dded9e4ad5268296f5ae437bd7aa115ea1bf62e7bc0abdd7a2`, o relatório food 765.144 bytes SHA-256 `6c8e0c98af51b60fe40d3bd0b326fb909525f1780b2086740748e158b6bd20ea` e seu selo anterior também passaram. Novo relatório: 26 JSONs decodificados com pins por recurso, 2 tag bindings e 10 métodos consumidores projetados, zero deferred no recorte. A CI seguinte fixa tamanho e digest da saída suplementar. O selo histórico com dois candidatos refere-se ao recorte anterior e permanece íntegro; não reescrever checkpoint histórico.

| Identidade | Evidência causal suficiente para o escopo individual |
|---|---|
| [Block of Uranium](items/block-of-uranium.md) | GloomothFindLightGoal.isValidTarget e GloomothEntity.tick: tag de bloco, emissão positiva, filtro de mothball e revalidação de posição; não equivale a raio de aquisição ou aura radioativa. |
| [Licowitch Radiant Essence](items/licowitch-radiant-essence.md) | LicowitchUseCrucibleGoal.tick copia wantStack, renova modo witch 10, lança ItemEntity com cooldown50; Crucible mantém seleção/débito/cap6. Não é loot da essência comum. |
| [Radiant Essence](items/radiant-essence.md) | Quatro receitas, três loot tables, advancement e tag de roubo; GingerbreadManStealGoal, GingerbreadManEntity e GingerbreadManStoreStolenItemsGoal: extração solicitada e nove identidades distintas para ramo de armor, não nove unidades. |
| [Radrock Uranium Ore](items/radrock-uranium-ore.md) | Loot/XP/ferramenta/fornalha/geração declarados, exposição por inventário separada; nenhum contato radioativo próprio do bloco. |

Quatro fichas com contrato estático delimitado, além de Remote Detonator no mesmo PR #1272. 167/184, 64/81 itens, 392/2497 globais na branch, 17 fichas restantes. A fronteira genérica de placement/mineração e IA não relacionada ao objeto não requer engenharia reversa integral. Tags/config efetivas, aceite de callbacks, world safety, runtime transformado, integração e QA física continuam separados. `NO_MUTATION / NOT_TESTED`; sem nova raiz ou fechamento do universo. CI final e merge obrigatórios.
