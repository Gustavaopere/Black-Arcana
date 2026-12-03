# Apotheosis 8.8.0 — afixos Generic stock

**2/2 contratos técnicos estáticos de fonte.** Recorte Generic do universo de 94 JSONs stock comprovado em [BREAKER-AFFIXES-8.8.0.md](BREAKER-AFFIXES-8.8.0.md), não universo integral do provider. Armor 27 e Breaker 13 preservados; total 42/94 nesta entrega.

| ID relativo | Ficha | Blob Git SHA-1 do JSON |
|---|---|---|
| generic/attribute/lucky | [Lucky](affixes/generic/attribute/lucky.md) | `653a7f78f236db59cb4c3fd20010cb81d375fec4` |
| generic/telepathic | [Telepathic](affixes/generic/telepathic.md) | `39c1bcc2be9c88a6b0f65e90e938635407209d87` |

## Proveniência e reprodução

Modlist publicada 22/09/2026 entrada 30, Apotheosis-1.21.1-8.8.0.jar, SHA-1 histórico 1e4837fcaf24fe73dba1082656736d872690b303. Reutiliza revisão e825cd9dcb9a6fff5e163659812ff32390e343a6 de Apotheosis, NeoForge 21.1.250 327897179428559b4dd7fd29ef3f9f83aa40452f, Placebo 9.9.2 d0ca04e61ff805461fbc957e38f3f3741e18cdae e espelho vanilla terceiro 1.21.1 414d16968de22d168f6b636a9e8d1f80401161d7, conforme os dossiês prévios. Conferir os links imutáveis e blobs com git rev-parse HEAD e git hash-object; percorrer os callsites relevantes. Recomputar StepFunction de Lucky nos níveis indicados; distinguir magnitude ADD_VALUE do valor efetivo, floor vanilla de Math.round Apotheosis. Conferir Telepathic com ambos overloads drops, fonte de arma de projétil, gate Vec3.ZERO, CommonHooks e ItemEntityPickupEvent. Não há execução do JAR físico nem inferência de paridade binária. Nenhum código de terceiro incorporado. Sem alteração runtime; NO_MUTATION, NOT_VERIFIED, NOT_TESTED.

## Próximo recorte

Melee possui 23 definições stock na mesma árvore pinada: 13 atributos, 6 mob_effect e 4 afixos especializados (cleaving, executing, festive, thunderstruck). Registrar fichas por identidade, inclusive lengthy distinto do breaker. Não confundir atributo com nova magia/cast. Prosseguir em ordem alfabética com a cadeia causal relevante.
