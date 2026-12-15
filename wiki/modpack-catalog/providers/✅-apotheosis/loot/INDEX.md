# Índice do catálogo — Apotheosis / Loot

> Catálogo documentado, contrato técnico estático, hooks mutadores e QA físico têm estados independentes. Uma pasta antiga ✅ não constitui prova.

**Catálogo desta árvore:** ✅ documentado no escopo indicado abaixo.

**Fichas catalogadas (somente fichas detectadas): 7/7.**

**Barra das fichas catalogadas:** `████████████████████ 100.0%`

**Catalogação da versão-fonte (independente da homologação de perks):** ✅ 7/7 fichas do escopo documentado; versão 8.8.0. [Fechamento e limites](../SOURCE-CATALOG-CLOSURE-8.8.0.md). Hooks mutadores e QA físico continuam pendentes.

**Barra do catálogo da versão-fonte:** `████████████████████ 100.0%`

**Limite da prova do catálogo:** A prova cobre a versão-fonte fixada; identidade do binário instalado não é inferida.

**Homologadas para perks (somente fichas detectadas): 7/7.**

**Barra dos contratos técnicos estáticos:** `████████████████████ 100.0%`

**Limite da homologação:** os certificados acima cobrem contratos técnicos estáticos; catálogo concluído não promove hooks mutadores nem QA físico.

**Contratos desta subpasta:** ✅ contratos técnicos estáticos de todas as fichas detectadas certificados; recorte documental, sem homologação de hooks mutadores, QA físico ou universo integral do provider.

| Catálogo | Objeto / habilidade identificada | Ficha | Contrato estático | Hooks mutadores | QA físico |
|---|---|---|---|---|---|
| ✅ | Affix Conversion | [ficha/affix-conversion.md](affix-conversion.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Affix Loot Injection | [ficha/affix-loot-injection.md](affix-loot-injection.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Gem Entity Drops | [ficha/gem-entity-drops.md](gem-entity-drops.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Gem Loot Injection | [ficha/gem-loot-injection.md](gem-loot-injection.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Random Affix Item | [ficha/random-affix-item.md](random-affix-item.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Random Gem | [ficha/random-gem.md](random-gem.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |
| ✅ | Reforge Item | [ficha/reforge-item.md](reforge-item.md) | ✅ certificado | ⚠️ não verificado | ⚠️ não testado |

## Critério do ✅

**Catálogo:** fichas cobertas por fechamento validado de fonte/artefato no manifesto alfabético, ou por certificado técnico individual. O ✅ de uma subpasta cobre apenas seu recorte; o provider exige prova de escopo fechado.

**Contrato estático:** somente fichas individualmente auditadas no manifesto [PERK-READY-CERTIFICATIONS.json](../../../meta/PERK-READY-CERTIFICATIONS.json) recebem ✅ nessa coluna, exigindo identidade, comportamento, parâmetros, targeting, custos, boundary de integração e validação documentados. Hook inseguro ou desconhecido nunca é presumido. Hooks e QA exigem seus próprios estados verificados no certificado, sem promoção a partir do catálogo.

Arquivos técnicos de apoio e inventários agregados continuam relevantes, mas não são contabilizados como objetos concluídos. O algoritmo deve ser revisado por provider antes de declarar universo fechado.
