# Summit — World Tier

**✅ Contrato técnico estático — fontes pinadas 8.8.0 e 8.9.0, sem paridade binária**

## Identidade e proveniência

Apotheosis 8.8.0, modid apotheosis; Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21. JAR `Apotheosis-1.21.1-8.8.0.jar`, SHA-1 histórico `1e4837fcaf24fe73dba1082656736d872690b303`, [modlist física declarada #030](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/d487474675ac20a6fd11491c9e26fc1a031302e0/PROJECT-INSTRUCTIONS/modlist/modlist.md). Fonte fixada `Shadows-of-Fire/Apotheosis@e825cd9dcb9a6fff5e163659812ff32390e343a6`. Sem nova leitura física ou equivalência binária comprovada. Valor serializado `summit`, ordinal 3 do enum [WorldTier](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/tiers/WorldTier.java). Não é dimension ID, raridade nem feitiço. Advancement `apotheosis:progression/summit` ([JSON stock](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/advancement/progression/summit.json), blob `2812458828800d1abe65f8a97b0858338f7049db`); parent `apotheosis:progression/ascent`.

## Ativação, targeting, custos e estado

Equipar itens Rare, Epic ou Mythic em head, chest, legs, feet e hand e matar minecraft:wither. Seis grupos obrigatórios de requisitos. A verificação de desbloqueio usa WorldTier.isUnlocked(Player,WorldTier):boolean, que consulta o progresso concluído da advancement, não mera existência do recurso. O jogador seleciona o tier via payload com validação no servidor; mudança manual é configurável. Comando de permissão 2 tem caminho administrativo distinto. Desbloquear não ativa automaticamente. A mudança persiste o tier no jogador; remove os ajustes PLAYERS do antigo e aplica os do novo, sem acumular perfis anteriores por design. Retorno antecipado se o tier é o mesmo e tutorial inativo. A cadeia, guardas e regras de spawn estão no [dossiê compartilhado](../WORLD-TIERS-8.8.0.md).

Custos de mana, cooldown de cast, projétil, AOE e distância de spell: N/A, trata-se de seleção de perfil, não execução de uma magia. Os requisitos de progressão acima são gates, não consumo de itens. O alcance de contexto de spawn não é alcance de combate. Receptores: player e mobs elegíveis, conforme o momento e o dispatcher, não todo o mundo simultaneamente.

## Componentes de ajuste stock

| ID (apotheosis:) | Target | Sort | Atributo / tipo | Operação | Valor | Blob Git SHA-1 |
|---|---|---:|---|---|---:|---|
| [summit/armor](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/tier_augments/summit/armor.json) | monsters | 100 | `minecraft:generic.armor` | add_value | 12 | `41dfe859bbffbacf832ee43a801bb6a81062b1e4` |
| [summit/armor_pierce](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/tier_augments/summit/armor_pierce.json) | monsters | 200 | `apothic_attributes:armor_pierce` | add_value | 15 | `d329e2b9840380acb81f8fb09ab00cc9278a4e35` |
| [summit/armor_toughness](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/tier_augments/summit/armor_toughness.json) | monsters | 150 | `minecraft:generic.armor_toughness` | add_value | 10 | `27d20c3827c05850d617293b7c5aa900a2df2289` |
| [summit/experience](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/tier_augments/summit/experience.json) | players | 100 | `apothic_attributes:experience_gained` | add_multiplied_total | 0.75 | `af23bd13278316f3b807af19905d1db996de109a` |
| [summit/luck](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/tier_augments/summit/luck.json) | players | 200 | `minecraft:generic.luck` | add_multiplied_total | 0.5 | `666d3f91fec2eb87015839ddd1f78557daa63136` |
| [summit/magic_reduction](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/tier_augments/summit/magic_reduction.json) | monsters | 500 | `magic` | reduction | 0.1 | `3333adf88ac851896d14d31f82aacbe731221fef` |
| [summit/max_eterna](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/tier_augments/summit/max_eterna.json) | players | 90 | `apothic_enchanting:max_eterna` | add_value | -25 | `aeeb57b70a861a1bf1d78a2ece3e1096a22bbbc3` |
| [summit/physical_reduction](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/tier_augments/summit/physical_reduction.json) | monsters | 400 | `physical` | reduction | 0.1 | `61aef97f082ecc2768e8bd07fee4e68970f5cb19` |
| [summit/prot_pierce](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/tier_augments/summit/prot_pierce.json) | monsters | 300 | `apothic_attributes:prot_pierce` | add_value | 10 | `1030178b5774adc03e32792ea85fab23e989a37d` |

O JSON max_eterna carrega condicionalmente a presença de apothic_enchanting; aplica um ADD_VALUE negativo ao atributo, não um custo de mana. A liquidação final depende do consumidor externo e dos demais modificadores; a prova diferencial abaixo resolve essa fronteira. Experience multiplica o XP de bloco/mob em AttributeEvents, com cast para int; Luck multiplica o atributo agregado, portanto base zero permanece zero sem outros componentes. As reduções física e mágica são valores de attachment antes da mitigação normal; fator 1−r por tipo coincidente, composição multiplicativa quando múltiplas entradas/tipos se aplicam. Não confundir com resistência a dano de itens; o consumidor do attachment não repete os filtros de bypass de DamageReductionAffix. Armadura e penetração são modificadores de atributos usados pela mitigação normal, não dano adicional direto. Ver fórmulas e referências do [dossiê](../WORLD-TIERS-8.8.0.md) e [contratos de armadura](../ARMOR-ATTRIBUTE-AFFIXES-8.8.0.md).

## Pesos de raridade

| Raridade | Peso base | Quality |
|---|---:|---:|
| [common](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/rarities/common.json) | 0 | 0 |
| [uncommon](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/rarities/uncommon.json) | 120 | 0 |
| [rare](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/rarities/rare.json) | 290 | 2.5 |
| [epic](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/rarities/epic.json) | 540 | 5 |
| [mythic](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/rarities/mythic.json) | 50 | 5 |

Pesos stock, não chances universais. A fórmula de TieredWeights é max(0, weight + Math.round(luck*quality)); filtros/pools e fallback de seleção podem alterar disponibilidade. Em sorteio de todos os cinco com luck=0 e sem filtro/fallback a soma dos pesos é 1000. Esses números não garantem a raridade de todo loot; objetos de outros registries possuem seus próprios pesos.

## Interoperabilidade e validação

Pontos observáveis: WorldTier.getTier/isUnlocked, map de pesos, seleção de TierAugmentRegistry e consumidores de atributos/attachments. Não autorizar mudança externa de tier, bypass de advancement, reroll global de mobs, nem duplicar modificadores. `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`; `NO_MUTATION`; hook `NOT_VERIFIED`; QA física `NOT_TESTED`. Reproduzir consultando enum, JSON de advancement, os 9 JSONs de ajuste listados, recursos de raridade e callsites com hashes no dossiê. Lacuna histórica resolvida no complemento diferencial abaixo.

## Migração diferencial 8.9.0 — 05/12/2026

Identidade física previamente registrada: SHA-1 `2d8b59070a221bcc2e3ea08b3b48cbf034b77c71`, SHA-256 `23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e`. Fonte oficial `Shadows-of-Fire/Apotheosis@7dd7cec26830074f1745529eb8f1f533092733d0`. A seção anterior preserva a proveniência 8.8.0. As tabelas stock, gates e cadeia relevante foram comparados por blobs e diffs oficiais; evidência reproduzível em [WORLD-TIERS-8.9.0.md](../WORLD-TIERS-8.9.0.md). Eterna pessoal = min(Eterna da mesa, MAX_ETERNA agregado); teto isolado neste tier = 75, sem outros modificadores. A ausência de ajuste em Pinnacle não fixa o valor agregado. O consumidor AE 1.6.2/1.6.4 conserva os seis blobs auditados. Fórmulas de XP e mitigação verificadas na fronteira AA 2.11.0; proteção shred tem limite 0.9, sem substituir prot_pierce. Sem nova leitura binária ou QA física; escopo stock, NO_MUTATION, hook NOT_VERIFIED, grau PINNED_SOURCE_WITH_RELEASE_SHA_ONLY.

## Contrato da versão declarada 8.8.0

Apotheosis-1.21.1-8.8.0.jar, SHA-1 histórico `1e4837fcaf24fe73dba1082656736d872690b303`, fonte `Shadows-of-Fire/Apotheosis@e825cd9dcb9a6fff5e163659812ff32390e343a6`. Os parâmetros, gates e pesos históricos acima são os da versão declarada; a lacuna histórica de AE 1.6.2 está resolvida na prova de fonte pinada. [Evidência de versão e consumidores AA 2.10.1/AE 1.6.2](../EVIDENCE-8.9.0-TIER-AUGMENT-OBJECTS.md#versão-declarada-880--contrato-causal-dos-27-recursos); não transportar cap PROT_SHRED 0.90 nem novos ramos de 8.9.0. Grau PINNED_SOURCE_WITH_RELEASE_SHA_ONLY, sem nova inspeção binária ou QA. NO_MUTATION / fail-closed.
