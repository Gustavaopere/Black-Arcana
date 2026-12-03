# Apotheosis 8.8.0 — afixos Breaker stock

**13 definições, 13 contratos técnicos estáticos na fonte.** Recorte de 94 recursos JSON sob affixes na árvore oficial completa (armor 27, breaker 13, generic 2, melee 23, ranged 15, shears 2, shield 11, weapon 1). Não é universo integral do provider. [Árvore pinada](https://github.com/Shadows-of-Fire/Apotheosis/tree/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes). Modlist publicada #030 mantém 8.8.0; SHA-1 físico histórico 1e4837fcaf24fe73dba1082656736d872690b303, não relido. Mesma identidade e limites de [ARMOR-ATTRIBUTE-AFFIXES-8.8.0.md](ARMOR-ATTRIBUTE-AFFIXES-8.8.0.md) e [ARMOR-MOB-EFFECT-AFFIXES-8.8.0.md](ARMOR-MOB-EFFECT-AFFIXES-8.8.0.md).

| Ficha | Blob Git SHA-1 do JSON | Estado |
|---|---|---|
| [Enlightened](affixes/breaker/ability/enlightened.md) | `44f0e840f02721c0fdc55719695ac1b86efbad35` | ✅ fonte estática |
| [Sandforming](affixes/breaker/ability/sandforming.md) | `97ec6260d640b8c2239afb82888196cdcfccca82` | ✅ fonte estática |
| [Stoneforming](affixes/breaker/ability/stoneforming.md) | `e034b59450bc04a89e6aa7650c884798aa3ab9b5` | ✅ fonte estática |
| [Supermassive](affixes/breaker/ability/supermassive.md) | `45919d595e4254a8e66d34673f8351251ed98686` | ✅ fonte estática |
| [Destructive](affixes/breaker/attribute/destructive.md) | `b308d1019bba61ba1d2580d9b0584732db3124b2` | ✅ fonte estática |
| [Experienced](affixes/breaker/attribute/experienced.md) | `8ab0126870af83b2a347acf0bb1bb56239c23201` | ✅ fonte estática |
| [Lengthy](affixes/breaker/attribute/lengthy.md) | `72c7fbe482b509f8b95e6f63fea18faa9b01651a` | ✅ fonte estática |
| [Submerged](affixes/breaker/attribute/submerged.md) | `92a3c2f6f5e5c4f3f6a8a81a07b83027e7b33d2d` | ✅ fonte estática |
| [Omnetic](affixes/breaker/effect/omnetic.md) | `690c11e604fb24d2f92ab8ca39c2076077a83618` | ✅ fonte estática |
| [Radial](affixes/breaker/effect/radial.md) | `9337240109f675442bc7053aec8eeb6fe566e499` | ✅ fonte estática |
| [Prosperous](affixes/breaker/enchantment/prosperous.md) | `24e54b4874c60ed163cbc316be44b3409212c87c` | ✅ fonte estática |
| [Spelunkers](affixes/breaker/mob_effect/spelunkers.md) | `92407c8c88e30ebd85df90ba3bab6f5bbedb2c7c` | ✅ fonte estática |
| [Swift](affixes/breaker/mob_effect/swift.md) | `c9928783e6267426442a3b290e905b26ba1c9d1e` | ✅ fonte estática |

## Evidências compartilhadas e reprodução

Fonte Apotheosis e825cd9dcb9a6fff5e163659812ff32390e343a6; Apothic Attributes 2.10.1 686361b2c7b0e76bf4158890bb8a2e42ef805622; Placebo 9.9.2 d0ca04e61ff805461fbc957e38f3f3741e18cdae; NeoForge 21.1.250 327897179428559b4dd7fd29ef3f9f83aa40452f; espelho vanilla terceiro declarado 1.21.1 414d16968de22d168f6b636a9e8d1f80401161d7 (não fonte oficial Mojang). Consultar links imutáveis em cada ficha; produtores, categoria/raridade, modificadores, StepFunction, cooldown e persistência dos dossiês de armadura são reutilizados; não reabrir 27 contratos. Reprodução: conferir blob de cada JSON via git hash-object, revisão via git rev-parse HEAD, recomputar tabelas pelo StepFunction float32 (getInt trunca), níveis Radial por truncamento/teto superior. Verificar callsites indicados comparando nomes Yarn no espelho e Mojang no patch. Sem código de terceiros incorporado. Tabelas são análise de fonte, não replay JVM.

**Atenção:** JSON Spelunkers usa Speed, Swift usa Haste. Sandforming/Stoneforming compartilham codec e consumidor, IDs/sets exclusivos distintos. Radial/Supermassive compartilham consumidor, mas Supermassive é ability de Pinnacle e Mythic; Radial é basic_effect. Não contar casts. Mundo/loot sob host. Enlightened tem produtor, colocação da tocha default, durabilidade e fronteira transacional comprovados no escopo de fonte; configuração custom condicionada. A chamada posterior direta a Item.useOn não comprova as mesmas garantias de snapshots do wrapper NeoForge. Mythic L=2 solicita −5, podendo reparar no host padrão; não promover QA física. Não inferir segurança física, compatibilidade, paridade binária ou autorização de hook. NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

## Fechamento Enlightened

A ficha [Enlightened](affixes/breaker/ability/enlightened.md) liga item configurado, default TORCH, contexto de colocação e liquidação de durabilidade vanilla/NeoForge/Apotheosis. A prova conserva o limite de proteção: sem promessa de evento de colocação transacional no pós-retorno, sem aprovação de mutação. Mesmo SHA histórico de release, revisão de fonte e versão de host; sem releitura física. Não reabrir outras 12 fichas.
