# Frontier — World Tier

**✅ Contrato técnico estático — fontes pinadas 8.8.0 e 8.9.0, sem paridade binária**

## Identidade e proveniência

Apotheosis 8.8.0, modid apotheosis; Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21. JAR `Apotheosis-1.21.1-8.8.0.jar`, SHA-1 histórico `1e4837fcaf24fe73dba1082656736d872690b303`, [modlist física declarada #030](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/d487474675ac20a6fd11491c9e26fc1a031302e0/PROJECT-INSTRUCTIONS/modlist/modlist.md). Fonte fixada `Shadows-of-Fire/Apotheosis@e825cd9dcb9a6fff5e163659812ff32390e343a6`. Sem nova leitura física ou equivalência binária comprovada. Valor serializado `frontier`, ordinal 1 do enum [WorldTier](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/tiers/WorldTier.java). Não é dimension ID, raridade nem feitiço. Advancement `apotheosis:progression/frontier` ([JSON stock](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/advancement/progression/frontier.json), blob `d713bf7858c08eb8a7d44ed10c001a47117fd894`); parent `apotheosis:progression/haven`.

## Ativação, targeting, custos e estado

Equipar itens Common, Uncommon, Rare, Epic ou Mythic em head, chest, legs, feet e hand, cinco critérios obrigatórios independentes. Não exige kill no JSON. A verificação de desbloqueio usa WorldTier.isUnlocked(Player,WorldTier):boolean, que consulta o progresso concluído da advancement, não mera existência do recurso. O jogador seleciona o tier via payload com validação no servidor; mudança manual é configurável. Comando de permissão 2 tem caminho administrativo distinto. Desbloquear não ativa automaticamente. A mudança persiste o tier no jogador; remove os ajustes PLAYERS do antigo e aplica os do novo, sem acumular perfis anteriores por design. Retorno antecipado se o tier é o mesmo e tutorial inativo. A cadeia, guardas e regras de spawn estão no [dossiê compartilhado](../WORLD-TIERS-8.8.0.md).

Custos de mana, cooldown de cast, projétil, AOE e distância de spell: N/A, trata-se de seleção de perfil, não execução de uma magia. Os requisitos de progressão acima são gates, não consumo de itens. O alcance de contexto de spawn não é alcance de combate. Receptores: player e mobs elegíveis, conforme o momento e o dispatcher, não todo o mundo simultaneamente.

## Componentes de ajuste stock

| ID (apotheosis:) | Target | Sort | Atributo / tipo | Operação | Valor | Blob Git SHA-1 |
|---|---|---:|---|---|---:|---|
| [frontier/armor](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/tier_augments/frontier/armor.json) | monsters | 100 | `minecraft:generic.armor` | add_value | 4 | `e17f88caa48a846c37d28a75006460be49d0a749` |
| [frontier/experience](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/tier_augments/frontier/experience.json) | players | 100 | `apothic_attributes:experience_gained` | add_multiplied_total | 0.35 | `2e3f447469f269e0c8b2e913ee95394051355758` |
| [frontier/luck](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/tier_augments/frontier/luck.json) | players | 200 | `minecraft:generic.luck` | add_multiplied_total | 0.2 | `2f76f277aafdfe50ca2d21f59d294f5bcf47f2b1` |
| [frontier/max_eterna](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/tier_augments/frontier/max_eterna.json) | players | 90 | `apothic_enchanting:max_eterna` | add_value | -55 | `57bc6b00c1c8fd5d790d5dbaa29c6012ee405f9a` |

O JSON max_eterna carrega condicionalmente a presença de apothic_enchanting; aplica um ADD_VALUE negativo ao atributo, não um custo de mana. A liquidação final depende do consumidor externo e dos demais modificadores; a prova diferencial abaixo resolve essa fronteira. Experience multiplica o XP de bloco/mob em AttributeEvents, com cast para int; Luck multiplica o atributo agregado, portanto base zero permanece zero sem outros componentes. Armadura e penetração são modificadores de atributos usados pela mitigação normal, não dano adicional direto. Ver fórmulas e referências do [dossiê](../WORLD-TIERS-8.8.0.md) e [contratos de armadura](../ARMOR-ATTRIBUTE-AFFIXES-8.8.0.md).

## Pesos de raridade

| Raridade | Peso base | Quality |
|---|---:|---:|
| [common](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/rarities/common.json) | 290 | 0 |
| [uncommon](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/rarities/uncommon.json) | 600 | 0 |
| [rare](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/rarities/rare.json) | 100 | 5 |
| [epic](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/rarities/epic.json) | 10 | 0 |
| [mythic](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/rarities/mythic.json) | 0 | 0 |

Pesos stock, não chances universais. A fórmula de TieredWeights é max(0, weight + Math.round(luck*quality)); filtros/pools e fallback de seleção podem alterar disponibilidade. Em sorteio de todos os cinco com luck=0 e sem filtro/fallback a soma dos pesos é 1000. Esses números não garantem a raridade de todo loot; objetos de outros registries possuem seus próprios pesos.

## Interoperabilidade e validação

Pontos observáveis: WorldTier.getTier/isUnlocked, map de pesos, seleção de TierAugmentRegistry e consumidores de atributos/attachments. Não autorizar mudança externa de tier, bypass de advancement, reroll global de mobs, nem duplicar modificadores. `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`; `NO_MUTATION`; hook `NOT_VERIFIED`; QA física `NOT_TESTED`. Reproduzir consultando enum, JSON de advancement, os 4 JSONs de ajuste listados, recursos de raridade e callsites com hashes no dossiê. Lacuna histórica resolvida no complemento diferencial abaixo.

## Migração diferencial 8.9.0 — 05/12/2026

Identidade física previamente registrada: SHA-1 `2d8b59070a221bcc2e3ea08b3b48cbf034b77c71`, SHA-256 `23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e`. Fonte oficial `Shadows-of-Fire/Apotheosis@7dd7cec26830074f1745529eb8f1f533092733d0`. A seção anterior preserva a proveniência 8.8.0. As tabelas stock, gates e cadeia relevante foram comparados por blobs e diffs oficiais; evidência reproduzível em [WORLD-TIERS-8.9.0.md](../WORLD-TIERS-8.9.0.md). Eterna pessoal = min(Eterna da mesa, MAX_ETERNA agregado); teto isolado neste tier = 45, sem outros modificadores. A ausência de ajuste em Pinnacle não fixa o valor agregado. O consumidor AE 1.6.2/1.6.4 conserva os seis blobs auditados. Fórmulas de XP e mitigação verificadas na fronteira AA 2.11.0; proteção shred tem limite 0.9, sem substituir prot_pierce. Sem nova leitura binária ou QA física; escopo stock, NO_MUTATION, hook NOT_VERIFIED, grau PINNED_SOURCE_WITH_RELEASE_SHA_ONLY.

## Contrato da versão declarada 8.8.0

Apotheosis-1.21.1-8.8.0.jar, SHA-1 histórico `1e4837fcaf24fe73dba1082656736d872690b303`, fonte `Shadows-of-Fire/Apotheosis@e825cd9dcb9a6fff5e163659812ff32390e343a6`. Os parâmetros, gates e pesos históricos acima são os da versão declarada; a lacuna histórica de AE 1.6.2 está resolvida na prova de fonte pinada. [Evidência de versão e consumidores AA 2.10.1/AE 1.6.2](../EVIDENCE-8.9.0-TIER-AUGMENT-OBJECTS.md#versão-declarada-880--contrato-causal-dos-27-recursos); não transportar cap PROT_SHRED 0.90 nem novos ramos de 8.9.0. Grau PINNED_SOURCE_WITH_RELEASE_SHA_ONLY, sem nova inspeção binária ou QA. NO_MUTATION / fail-closed.
