# Fechamento do universo estático — Alshanex Familiars 5.1

CATALOG_PUBLISHER_ARTIFACT_SCOPE_ONLY
version=5.1
artifact_sha1=063a3422929d55ff2d96f5a3b4822ef3d933ac8e
artifact_sha256=5044b0c905e73d3c986e395fa0e8c68eff509b4aba6e735c9639bb42d55d86d2
artifact_size_bytes=27068800
installed_artifact_identity=NOT_VERIFIED
physical_qa=NOT_TESTED
mutating_hook=NOT_VERIFIED

**116/116 contratos individuais certificados · STATIC_TECHNICAL_CATALOG_ONLY · SHA_EXACT_BINARY_BEHAVIOR.**

## Identidade

Minecraft 1.21.1, NeoForge 21.1.250, Java 21. Modlist #023 declara alshanex_familiars-1.21.1_v5.1.jar, [modlist](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/main/PROJECT-INSTRUCTIONS/modlist/modlist.md) blob 15bf19431be467532d97acd3d44ed5d567b44f36, dossiê f56a57dc3af2cfaec0b127e5339f193a6c2cdbf8. Publisher [CF 9681347](https://www.curseforge.com/minecraft/mc-mods/alshanexs-familiars/files/9681347), 27068800 bytes, SHA-1 063a3422929d55ff2d96f5a3b4822ef3d933ac8e, SHA-256 5044b0c905e73d3c986e395fa0e8c68eff509b4aba6e735c9639bb42d55d86d2. Dependências causais FamiliarsLib 2.1 CF 9681334, Iron's 3.16.4 CF 9702219; Tunes n' Tomes 1.1.0-HOTFIX declarado, ramo compat condicional; engine dev gerado NeoForge 21.1.250, não cópia instalada.

## Universo delimitado e reconciliação

| Família | Certificados |
|---|---:|
| [Itens](items/INDEX.md) | 55 |
| [Rituais](rituals/INDEX.md) | 19 |
| [Magias](spells/INDEX.md) | 7 |
| [Sistemas](systems/INDEX.md) | 35 |
| Total | 116 |

[Inventário](PUBLISHER-5.1-INVENTORY.md) e [roster de descoberta](EXACT-5.1-DISCOVERY-ROSTER.md) reconciliam 74 IDs de item, 26 de entidade, 11 de bloco, 7 magias, 19 receitas de altar, 1 efeito próprio, 1 componente de escultura e 1 attachment de guia. Contagem semântica não é soma de registros: saídas de ritual, wrappers, ingredientes, entidades de impacto, efeitos auxiliares e IDs alternativos integram as raízes correspondentes. Atributos, aquisição, equipamento, spell goals e passivas dos 13 familiares vinculados a fichas. Censo das 19 classes de escopo, seis mixins e construtores/callbacks/overrides revisados nos replays 48068088508 e 48102643856.

- Ingredientes Life Gem, Rusty Helmet, Familiar Tome e Spider Fang (sem cura stock demonstrada), wrappers, guia informacional, estátuas e escultura como partes do ritual/estação, áudio e partículas do Bard/spawn, avanços sem efeito autônomo, armazenamento/apresentação e traits de locomoção/proteção não duplicam objetos. Ações relevantes permanecem descritas nos contratos correspondentes.
- Quatro mixins Scare → Familiar Threat Avoidance; Cleanse → Cleric Cleanse Transformation; FrozenLivingEntity → Ice Chamber/Ice Age. Eventos de cast/damage/teleport/stun/compat Melody/automação reconciliados. Impostor Druid/Hunter/Mage pertence à cadeia Truth Mirror e Illusionist Item Stealing. Não duplicar dispatch herdado da biblioteca/host.
- Última raiz independente: [Dragon Warrior Abyssal Shroud](systems/dragon-warrior-abyssal-shroud.md); [Replay publisher 48148987814/job 147770638882](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48148987814/job/147770638882) provou hierarquia IMagicEntity, gates, corpo e geometria host. Nenhuma lacuna causal material restante no universo stock relevante identificado. Não reabrir por hipótese de integração futura.

## Reprodução

Auditores existentes em docs/qa, especialmente `alshanex_51_switcheroo.py --alshanex alshanex.jar --irons irons.jar --familiarslib familiarslib.jar --verify`, workflow .github/workflows/alshanex-51-switcheroo.yml, publishers pinados; saídas ALSHANEX_51_DISCOVERY, NEXT, RESOURCE, SCOPE_CLASS, SCOPE_RESOURCE, SCOPE_HIERARCHY, EVENT_METADATA. Provas anteriores vinculadas nas fichas e no inventário. [Replay 48068088508](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48068088508) e [48102643856](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48102643856) aprovados; HEAD 0615c9d2843d852aa81716762d738752a1a76e5a teve 72/72 workflows success. Último publisher job aprovado no HEAD f22fd567cba9abf3cee46436b5d9f35dba06ce33; não equivale à CI integral do HEAD final. Bijeção índice/ledger verificada (116 chaves únicas, 55/19/7/35), gates canônicos de índice e CI final obrigatórios.

## Limites

[Índice](INDEX.md), [ledger](../../meta/PERK-READY-CERTIFICATIONS.json). Escopo estático relevante do publisher 5.1 encerrado; installed_artifact_identity=NOT_VERIFIED, mutating_hook=NOT_VERIFIED, physical_qa=NOT_TESTED, perk_certification=NOT_CERTIFIED, NO_MUTATION, fail-closed. Sem inferir identidade física, comportamento de datapacks/configs, mutação ou QA. PR canônico [#1359](https://github.com/Gustavaopere/Black-Arcana/pull/1359), branch catalog/provider/alshanex-familiars, main observada 72f8d8c1bdf017ddf79626fac8d5df678921c04a. Integração depende de gates e merge efetivamente confirmados.
