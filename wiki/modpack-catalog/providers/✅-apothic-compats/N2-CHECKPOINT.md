# Continuidade N2 — Apothic Compats 0.2.4.2

09/12/2026 — ChatGPT, CATÁLOGO - 1 APOTHIC COMPATS (numeração inicial sugerida, histórico não confirmado).

Ciclo N2 justificado por lacuna material: PR histórico [#155](https://github.com/Gustavaopere/Black-Arcana/pull/155) mergeado em 09/09 (merge `063135e690b4c066db582be1be6dd1e1387f1758`), fecha magia standalone e deduplicação, não fichas N2 individuais. Índice atual 0/0 detectado não encerra universo. Manifesto PERK-READY-CERTIFICATIONS sem entradas deste provider. Nenhum PR aberto localizado pela busca apothic compats/apothic-compats; branch histórica mergeada não deve ser sobrescrita. Novo ciclo N2 usa `catalog/provider/apothic-compats`. Base main observada `729852304718ef64447b1733a73f90893e76b77e`. Versão mantida na modlist atual #033; SHA-1 e source conforme fichas; upstream 0.2.6.1 não instalado. Source 0.2.4.2 verificado via commit e gradle.properties; release CF 8483936. Sem prova binária SHA-256; acesso de rede do executor a GitHub/Forge CDN falhou por DNS; API GitHub de conteúdo funcionou. Não solicitar JAR local prematuramente.

## Lote source
- ⚠️ [Candle Holder — Arcana](candle-holder-arcana.md)
- ⚠️ [Double Skull — Quanta](double-skull-quanta.md)
- ⚠️ [Magical Dart](magical-dart.md)
- ⚠️ [Magical Potato](magical-potato.md)
- ⚠️ [Projectile velocity — passe de atributo](projectile-velocity.md)
- ⚠️ [Skull Candle — Arcana e Quanta](skull-candle-stats.md)

Main: 0 contratos individuais certificados observados. Branch: 6 fichas parciais, 0 certificadas; denominador integral ainda não fechado. Não somar a cobertura histórica de 47/100 ao ledger N2 atual. Sem alteração no manifesto global antes de certificação. Sem merge parcial.

## Próximo trabalho
Inventariar affixes regulares/ancient, gems, loot/gear/invaders, categorias, slot groups e dados de Curios com identidade independente; separar variantes e componentes técnicos, validar dados gerados e consumidores na versão instalada. Fonte `ApothicCompats.data(GatherDataEvent)` registra geradores de Aether, AE2, Alex's, Allthemodium, Ars, Born in Chaos, Cataclysm, Create, Curios, Deep Aether, Deeper Darker, Farmer's Delight, Friends & Foes, Eternal Starlight, Malum, Mekanism, Mowzie, Bumblezone, Twilight e Undergarden. `ModAffixRegistry.registerAffixes()` comprova seis codecs customizados (magical_dart, magical_potato, scythe/staff cleaving/thunderstruck). `Comp.register` comprova 11 Curios condicionais a curios e startup `Curios.enableCustomCurios` (default true); `ModCurioItem` stack 1, canEquipFromUse=true; falta analisar tags/slots e loot efetivo para fichas independentes. Priorizar affixes e gems em ordem alfabética. JAR oficial e/ou prova de release SHA-256, parâmetros e consumidores permanecem pendentes. Reutilizar [README](README.md) e [proveniência](EVIDENCE-AND-PROVENANCE.md). CI verificar no HEAD publicado, não presumir aprovação.

## Lote 2 — 09/12/2026

PR #1366, base main 729852304718ef64447b1733a73f90893e76b77e, HEAD anterior 0392fb8b73a2e18f982c64da4828860e2ee34db6. 14 fichas observadas, 6 candidatos source/release SHA-1, 0 certificados no ledger, 0 integrados na main. [Inventário source](SOURCE-ROSTER-0.2.4.2.md). Retificação: JSONs stock scythe/staff Thunderstruck usam codec nativo apotheosis:thunderstruck, não os registrados custom. Cleaving custom descarta retorno getAttackStrengthScale(300); não escreve ticker. SHA-256 CDN e CurseMaven falharam por DNS; grau PINNED_SOURCE_WITH_RELEASE_SHA_ONLY permitido nas regras vigentes, sem paridade binária. Tentativa de envio do ledger de 3,89 MB falhou por erro de transporte H2; candidatos preservados em EVIDENCE-CERTIFICATION-CANDIDATES.json sem promoção. Índices reconciliados conforme gerador lido, CI pendente. Próximo: publicar ledger com transporte alternativo, Curios, gems e affixes restantes; universo aberto; sem merge parcial.

### Publicação dos certificados

Transporte alternativo via blob separado funcionou: a818e96d3e423585de531949b1616dda9d125b31. 6/14 fichas detectadas certificadas, 8 parciais; main 0. Progresso global de fichas observadas da branch 1373/2991, provider integral 7/164 na main (recorte). CI aguarda execução no novo HEAD. Não há merge.

## Lote 3 — Curios

HEAD anterior 20240f3ec7741a1fbc6a97392b5029f106ac64c9, base main 729852304718ef64447b1733a73f90893e76b77e; 11 itens-base individualizados, 25 fichas observadas, 6 certificados no ledger e 11 candidatos adicionais (não certificados até publicação), 0 integradas na main. [Evidência Curios](EVIDENCE-CURIOS-9.6.1.md) fixa host 9.6.1 e divergência piso NeoForge 21.1.265 vs 21.1.250 declarado. Publicação de candidatos será separada do ledger por limitação de transporte. Próximo: publicar candidatos, affixes armor/attribute, gems, perfis invader. CI pendente no novo HEAD.

## Lote 4 — 09/12/2026

HEAD anterior 5d9c1f794419b7317be7da013c5886d197ecc26c, base main 729852304718ef64447b1733a73f90893e76b77e. CI geral e index coverage deste HEAD aprovadas (48294364196, 48294364188). Cinco novas fichas: scythe_proficiency, ward_capacity, ward_integrity, inebriation, sculky; 10 JSONs regular/ancient verificados. 34 fichas observadas, 6 certificados, 11 candidatos Curios, 17 demais parciais; main 0. Próximo: consumidores finais Malum/Aether/Deeper Darker, demais affixes (curios/attribute/abjured). Não presumir equivalência binária ou runtime ativo.

### Publicação do lote Curios — 09/12/2026

Blob do ledger e4de3ed8dc35db4a7f850c64a57b97fd9ed4bb00 criado e vinculado ao commit com onze certificados Curios, preservando os 1373 certificados anteriores por comparação JSON individual e todos os metadados globais. Compactação restrita às entradas Apothic Compats, racional por campo presente e evidência completa nas fichas. 17/34 fichas detectadas certificadas; 17 parciais; main 0. Progresso branch global 1384/3011 fichas detectadas. Gate de versão Curios permanece documentado e NÃO comprova launch. Próximo: atributos de Curios em ordem alfabética; verificar consumidores Malum, Ars e Deeper Darker; preservar source/artefato exato. CI no novo HEAD pendente.

## Lote 5 — Curios atributos (A–B)

HEAD anterior fadb3c9fe1e5fb02dbfeebf5f90da83a46cc0398; base main 729852304718ef64447b1733a73f90893e76b77e. 5 novas fichas regular/ancient, 10 recursos; Adamantine, Aquatic, Berserking com consumidores nativos reutilizados, candidatos à certificação; Abjured/Adept aguardam evidência Lodestone/Malum 1.8.2 (conflito de licença source documentado no catálogo Malum; não presumir implementação). Modlist não contém Aether nem Ancient Reforging (busca literal), perfis condicionais não assumidos ativos. Placebo 9.9.2 StepFunction pinado d0ca04e..., blob 00b0659c... confirma passo .01, arredondamento e extrapolação. 17/39 certificados observados, 3 novos candidatos, 19 demais parciais; main 0. Próximo: Blessed, Destructive, Experienced, Fireproof, Graceful. CI novo HEAD pendente.

## Lote 6 — Curios atributos (B–G)

HEAD anterior 64c3b036cb7155ac03a9d639235444d4478c374e; base main 729852304718ef64447b1733a73f90893e76b77e. Blessed, Destructive, Experienced, Fireproof, Graceful: cinco fichas, dez JSONs, consumidores nativos e cadeia Curios delimitados. 17/44 certificados no ledger, 8 candidatos novos acumulados, 19 demais parciais; main 0. Próximo: Gravitational, Intricate, Ironforged, Lacerating, Lucky. NO_MUTATION; sem SHA-256/QA. CI pendente no novo HEAD.

## Reconciliação de main — 09/12/2026

Main avançou de 729852304718ef64447b1733a73f90893e76b77e para ec64060203ff64fcb068f3ae3b310aa22e55e63a, merge #1365 (Apothic Compat, provider distinto). Branch anterior b7f03b4eb99606285654934dd830e1ed44531031. Preservados os cinco arquivos do provider alheio exatamente por SHA da main, seus dois novos certificados e metadados compartilhados. Ledger combinado blob b98451be4d6b8248b462a8c15d11466e52d3c5cb: 1369 certificados main + 17 deste provider; todos os valores dos registros anteriores comparados individualmente sem diferenças e metadados JSON semanticamente idênticos à main. Compactação apenas da apresentação dos metadados compartilhados e entradas deste provider para respeitar limite de transporte; nenhuma alteração semântica alheia. Índice global branch 1386/3023 fichas, main 8/164 providers integrais no recorte atual. Apothic Compats 17/44, 8 candidatos adicionais, 19 parciais, main 0; PR #1366 único e draft. Próximo Gravitational. CI do merge commit ainda não verificada.

## Lote 7 — Curios atributos (G–L)

HEAD anterior 16d0bfad8a03cb46916254e945b6d74ccef092b6; base main ec64060203ff64fcb068f3ae3b310aa22e55e63a. Gravitational, Intricate, Ironforged, Lacerating, Lucky: cinco fichas, dez JSONs, consumidores nativos e cadeia Curios delimitados. 17/49 certificados no ledger, 13 candidatos adicionais, 19 demais parciais; main 0. Próximo: Mana, Murderous, Mystic, Oxygenated, Regenerative. NO_MUTATION; sem SHA-256/QA. CI pendente no novo HEAD.

## Lote 8 — Curios Mana a Regenerative

HEAD anterior 3bdd8ac8b0943f6d3d68ffcd7fae1bb00142e59e; main reconciliada ec64060203ff64fcb068f3ae3b310aa22e55e63a. Cinco fichas/10 JSONs novos; quatro candidatos com consumidores nativos ou Ars Nouveau 5.14.0 fixado; Mystic parcial (regular scythe/ADD_VALUE, ancient Curios/ADD_MULTIPLIED_BASE, consumidor Lodestone não comprovado). Branch 17/54 certificados observados, 17 candidatos não publicados, 20 parciais restantes; global 1386/3033. Próximo: Scythe Proficiency, Spell Damaged, Spiritual, Stalwart, Submerged, Vampiric, Vandalous, Windswept. NO_MUTATION.

## Lote 9 — Curios Scythe Proficiency a Stalwart

HEAD anterior ebc406e1fed0b56844e11ff1ee95264b9de32fb6; main reconciliada ec64060203ff64fcb068f3ae3b310aa22e55e63a. Quatro fichas/8 JSONs; três candidatos completos de fonte, Scythe Proficiency parcial. Spell Damaged comprovado em Ars Nouveau 5.14.0 por IDamageEffect e BubbleEntity. Branch 17/58 certificados observados, 20 candidatos não publicados, 21 demais parciais; global 1386/3037. Próximo Submerged, Vampiric, Vandalous, Windswept. NO_MUTATION.

## Lote 10 — Curios Submerged a Windswept

HEAD anterior ff94a656930315df8ed40962cf0baefe065bb451; main reconciliada ec64060203ff64fcb068f3ae3b310aa22e55e63a. Quatro fichas/8 JSONs; três candidatos completos de fonte, Vandalous parcial. Série Curios attribute documentada. Branch 17/62 certificados observados, 23 candidatos não publicados, 22 demais parciais; global 1386/3041. Próximo: comparar árvore de affixes restantes ao índice e seguir primeira categoria ainda não documentada; consolidar candidatos sem adulterar ledger. NO_MUTATION.

### Publicação dos 23 contratos Curios Attribute — 09/12/2026

HEAD anterior 83152d593bf6ef07683fc3c13f8a00fe9ec457e6; base main ec64060203ff64fcb068f3ae3b310aa22e55e63a. Ledger blob 5518e17c29b1d8e6117a7347957ede3b10b75ac1. Para satisfazer limite ~4MiB de transporte, compactação EXCLUSIVAMENTE de whitespace/serialização de 106 entradas existentes de Apotheosis no arquivo compartilhado (adamantine a gems/core/brawlers); nenhum campo, valor ou registro removido/alterado, nenhum arquivo do provider alheio editado. Comparação JSON individual de todos os 1386 certificados anteriores, dos metadados globais e dos 23 novos com candidatos confirmou igualdade; 1409 entradas totais. Payload JSON 4188907 bytes. Atualizados os 23 estados individuais e índices; 40/62 certificados estáticos observados (64,5%), 22 parciais, nenhum hook ou QA promovido, main 0 para Apothic Compats. Global branch 1409/3041 fichas observadas, global main 8/164 providers integrais no recorte. Próximo: restante alfabético dos affixes via árvore fonte. Sem merge parcial, NO_MUTATION. CI do novo commit pendente.

## Lote 11 — Dart Shooter condicionado

HEAD anterior a4c75c5483aa4fe0b4b1757198a04e3179a50f72; base main ec64060203ff64fcb068f3ae3b310aa22e55e63a. 13 fichas novas/26 recursos regular/ancient: quatro atributos, Prosperous e oito MobEffectAffix; Magical Dart já certificado, sem duplicação. Aether ausente da modlist pinada; perfis documentados mas sem promover dependência ausente, downstream e compatibilidade da arma não presumidos. Retificações explícitas: Elven usa projectile_damage (não arrow_damage); Streamlined pode compor com passe adicional do addon; Acidic/Deathbound/Ivy Laced ancient têm stacking_limit omitido/default255. Branch 40/75 fichas estáticas certificadas, 35 condicionais/parciais; global 1409/3054. Próxima família melee/mob_effect anti_virulence etc. NO_MUTATION, sem merge parcial.

## Lote 12 — melee/mob_effect A–C

HEAD anterior 09b90ad5149a77d27a32e1e1f469c111747678f7; main ec64060203ff64fcb068f3ae3b310aa22e55e63a. CI geral e índice aprovados no HEAD anterior (48361641055/48361641353). Cinco novas fichas/10 JSONs (anti_virulence, beenergized, blasting, brittle, crystallized); quatro perfis de mods não encontrados na modlist pinada, Blasting com consumidor Ars 5.14.0 pinado e lacuna de callsites alternativos. Branch 40/80 certificados, 40 parciais/condicionados; global 1409/3059; main 0 certificados do provider. Próximo Featherweight, Freezing, Frosted, Hidden, Hive Protected. Sem merge parcial, NO_MUTATION. CI novo HEAD pendente.

## Lote 13 — melee/mob_effect F–H

HEAD anterior 93f44f5ccd0555b0b66c2d6bd7e124063cb451b3; main ec64060203ff64fcb068f3ae3b310aa22e55e63a. Cinco fichas/10 JSONs novos, Featherweight, Freezing, Frosted, Hidden, Hive Protected; quatro perfis condicionais de dependências não encontradas; Freezing e Blasting consumidores Ars delimitados, Blasting incluindo Flare antecipado. Branch 40/85 certificados, 45 parciais/condicionados, dois candidatos Ars ainda não publicados; global 1409/3064. Próximo Mana Regen, Paralyzed, Shocking, Snaring, Virulence. Sem merge parcial, NO_MUTATION. CI novo HEAD pendente.

## Lote 14 — melee/mob_effect M–V

HEAD anterior cfd44cd48746e94283a7b94ed8e8a180d208367c; main ec64060203ff64fcb068f3ae3b310aa22e55e63a. Cinco fichas/10 JSONs novos, Mana Regen, Paralyzed, Shocking, Snaring, Virulence. Família melee/mob_effect integralmente individualizada (15 pares regular/ancient); cinco candidatos com consumidores Ars 5.14.0 pinados, dez condicionais de mods não encontrados. Branch 40/90 certificados, 50 parciais/condicionados; global 1409/3069. Próximo publicar cinco certificados Ars, depois perfis potato_cannon; sem merge parcial, NO_MUTATION. CI novo HEAD pendente.

### Certificados melee Ars — 09/12/2026

HEAD anterior a417b3c13837f57808964da0cd24b4b0cdef0c29, main ec64060203ff64fcb068f3ae3b310aa22e55e63a. Cinco contratos publicados (Blasting, Freezing, Mana Regen, Shocking, Snaring); consumidores Ars 5.14.0, dispatcher e cooldown AA 2.10.1 comprovados. Ledger blob 4bde74807c5cd5b131cea89cbae3ad6dcc97e919; compactação exclusivamente de whitespace de 32 registros existentes Apotheosis (gems/core/breach a invaders/endermite-the-end), comparação JSON de todos os 1409 registros anteriores, metadados e cinco novos confirmada; 1414 entradas. Branch 45/90 certificados, 45 parciais/condicionados; global 1414/3069. Main 0 deste provider; global 8/164. Próximo Potato Cannon, após conferir HEAD e gates. NO_MUTATION; sem merge parcial. CI pendente no novo HEAD.

## Lote 15 — Potato Cannon atributos, Reclaimed, Acidic

HEAD anterior c545a81d89171c313ea142102c50376303a0028f; main ec64060203ff64fcb068f3ae3b310aa22e55e63a. Cinco fichas/10 JSONs; fonte Create 6.0.10 tag fixada, evidência compartilhada de disparo instantâneo, categoria/snapshot, recarga e projétil. Agile não prova alteração de reload, Elven usa owner atual, Windswept velocidade do portador, Acidic Sundering nativo; quatro candidatos, Reclaimed pendente ligação GetEnchantmentLevelEvent. Branch 45/95 certificados, 50 parciais/condicionados; global 1414/3074. Próximo Blighted, Deathbound, Ensnaring, Fleeting, Grievous. NO_MUTATION; sem merge parcial; CI pendente no novo HEAD.

## Lote 16 — Potato Cannon efeitos I

HEAD anterior 7001f6551a06619b2a194a9920f3afb8b4e2b67a; main ec64060203ff64fcb068f3ae3b310aa22e55e63a. Cinco fichas/10 JSONs: blighted, deathbound, ensnaring, fleeting, grievous; consumidores vanilla 1.21.1 e AA 2.10.1 reutilizados, targeting, snapshot, cooldown e stacking documentados; candidatos a certificado. Branch 45/100, global 1414/3079. Próximo Ivy Laced, Shulkers e ranged; NO_MUTATION, sem merge parcial. CI pendente.

## Lote 17 — Potato Cannon efeitos II e ranged

HEAD anterior f422d582813a970b16db5f5b040de6501927c25d; main ec64060203ff64fcb068f3ae3b310aa22e55e63a. Cinco fichas/10 JSONs; Ivy Laced e Shulkers, Gooey e Virulence condicionais (Undergarden ausente), Mana Regen ranged aplica ao alvo, não ao owner. Três novos candidatos. Branch 45/105, global 1414/3084. Próximo publicar contratos elegíveis e continuar Scythe. NO_MUTATION; sem merge parcial; CI pendente.

### Certificação Potato Cannon e Mana Regen ranged

HEAD anterior f7d50303a5e8522b8f7ad163329530542ee4f476; main ec64060203ff64fcb068f3ae3b310aa22e55e63a. 12 contratos de fonte certificados: affix-potato-cannon-attribute-agile.md, affix-potato-cannon-attribute-elven.md, affix-potato-cannon-attribute-windswept.md, affix-potato-cannon-mob-effect-acidic.md, affix-potato-cannon-mob-effect-blighted.md, affix-potato-cannon-mob-effect-deathbound.md, affix-potato-cannon-mob-effect-ensnaring.md, affix-potato-cannon-mob-effect-fleeting.md, affix-potato-cannon-mob-effect-grievous.md, affix-potato-cannon-mob-effect-ivy-laced.md, affix-potato-cannon-mob-effect-shulkers.md, affix-ranged-mob-effect-mana-regen.md. Cinco nomes de arquivos normalizados para hífen (sem duplicação), referências corrigidas. Ledger blob d72139dbfd3d26de22b97defd9ead861f79f5afe; compactação apenas whitespace de 56 registros preexistentes de Apotheosis (invaders/evoker-the-end a rogue-spawners/swarm-cave-spider), comparação JSON de todos os 1414 registros anteriores, metadados e 12 novos confirmada. Branch 57/105; 48 parciais/condicionados; global 1426/3084. Main 0 provider, global 8/164. Reclaimed continua pendente; próximos Scythe. Sem mutação/QA ou merge parcial; CI pendente.

## Lote 18 — Scythe atributos I

HEAD anterior 804ce3e93b87a570eaab3fc59c265b7f6ae6581e; main ec64060203ff64fcb068f3ae3b310aa22e55e63a. Cinco fichas/10 JSONs; berserking, forceful, giant_slaying, glacial, graceful; evidência Malum 1.8.2 pinada, gate directEntity físico, melee/sweep/Rebound, sem confundir atributo vivo com snapshot. Cinco candidatos. Branch 57/110, global 1426/3089. Próximo Infernal, Intricate, Lacerating, Lengthy, Murderous. NO_MUTATION, sem merge parcial. CI pendente.

## Lote 19 — Scythe atributos II

HEAD anterior 71d4f61114e2f4a6817280c352c4a9e1828ad2f7; main ec64060203ff64fcb068f3ae3b310aa22e55e63a. Cinco fichas/10 JSONs; infernal, intricate, lacerating, lengthy, murderous; fórmulas AA e vanilla pinadas, distinção de crítico/alcance e dano snapshot. Dez candidatos acumulados. Branch 57/115, global 1426/3094. Próximo Piercing, Vampiric, Vandalous, Violent. NO_MUTATION; CI pendente.

## Lote 20 — Scythe atributos III

HEAD anterior 0673d2afe94669932e0b783c05eb17334f548204; main ec64060203ff64fcb068f3ae3b310aa22e55e63a. Quatro fichas/8 JSONs: piercing, vampiric, vandalous, violent; Vandalous parcial (Lodestone); demais três candidatos, total 13. Branch 57/119, global 1426/3098. Próximo publicar candidatos e Scythe Executing/Festive/mob_effect. NO_MUTATION; CI pendente.

### Certificação Scythe atributos

HEAD anterior f9c0fe4c39587a0553990c282a0351dd2378edff; main ec64060203ff64fcb068f3ae3b310aa22e55e63a. 13 contratos certificados: affix-scythe-attribute-berserking.md, affix-scythe-attribute-forceful.md, affix-scythe-attribute-giant-slaying.md, affix-scythe-attribute-glacial.md, affix-scythe-attribute-graceful.md, affix-scythe-attribute-infernal.md, affix-scythe-attribute-intricate.md, affix-scythe-attribute-lacerating.md, affix-scythe-attribute-lengthy.md, affix-scythe-attribute-murderous.md, affix-scythe-attribute-piercing.md, affix-scythe-attribute-vampiric.md, affix-scythe-attribute-violent.md. Ledger blob 845dc6afcd7a0e8e01fdb687fa51160ef8d34bbc; compactação exclusivamente whitespace de 56 registros preexistentes Apotheosis (rogue-spawners/swarm-fast-cave-spider a items/diamond-upgrade-smithing-template), igualdade JSON dos 1426 anteriores, metadados e 13 novos verificada; 1439 entradas. Branch 70/119; 49 parciais/condicionados; global 1439/3098. Main 0 provider, global 8/164. Vandalous parcial; próximo Scythe Executing/Festive/mob_effect. Sem mutação/QA ou merge parcial; CI pendente.

## Lote 21 — Scythe habilidades/efeitos I

HEAD anterior c3ce160dc5a67ac864c8fc45e37a2dd76361483f; main ec64060203ff64fcb068f3ae3b310aa22e55e63a. Executing, Festive, Bloodletting e Caustic, oito JSONs; consumidores host 8.8.0/AA2.10.1, gate de execução e rota de drops. Quatro candidatos. Branch 70/123, global 1439/3102. Próximos Elusive, Omniscient, Sophisticated, Weakening. NO_MUTATION; CI pendente.

## Lote 22 — Scythe efeitos II

HEAD anterior 7c342b5e44f41f22525654c1c9fd75be79e86abd; main ec64060203ff64fcb068f3ae3b310aa22e55e63a. Elusive, Omniscient, Sophisticated, Weakening, oito JSONs; oito candidatos acumulados. Scythe 24 pares de perfis individualizados (inclui Cleaving/Thunderstruck anteriores), Vandalous parcial; demais aptos após publicar certificados. Branch 70/127, global 1439/3106. Próximo publicação e Staff. NO_MUTATION; CI pendente.

## Lote 23 — Staff I, correção CI

HEAD anterior 0d579ae17a8d655a438abfd96694f7f8430d719a; main ec64060203ff64fcb068f3ae3b310aa22e55e63a. Corrigido Diff sanity (run 48382834031, job 148585231512, whitespace final em scythe-executing/festive); índice anterior aprovado (48382835090). Quatro fichas Staff/8 JSONs novos, evidência compartilhada de produtores Malum 1.8.2. Branch 70/131 certificados observados, global 1439/3110. Oito Scythe candidatos anteriores permanecem a publicar; Staff parcial até fechar consumo relevante. Próximo Staff melee/attribute/giant_slaying, graceful, intricate, lacerating, magekilling. CI pendente. NO_MUTATION, sem merge parcial.

### Publicação de oito contratos Scythe

HEAD anterior 79df5eb42242f219814708ab3f1cbc090a0dab99; main ec64060203ff64fcb068f3ae3b310aa22e55e63a. Inscritos Executing, Festive, Bloodletting, Caustic, Elusive, Omniscient, Sophisticated e Weakening; ledger blob ac371706cc0d71be330fe35a315aa8b5ee1beae1. Transporte: compactação exclusivamente de whitespace/serialização de 36 registros preexistentes do manifesto compartilhado, sem edição de fichas alheias. Comparação JSON dos 1439 registros anteriores, metadados e oito novos comprovou igualdade de valores; 1447 entradas. Branch 78/131, 53 parciais/condicionados, global 1447/3110; main 0 deste provider, global 8/164. Próximo Staff melee/attribute/giant_slaying. Sem merge parcial, NO_MUTATION; CI pendente no novo HEAD.

## Lote 24 — Staff atributos II e evidência de bolts/charges

HEAD anterior 2f1a9287ade9ea30e7bf15b39c769af3748376d5; main ec64060203ff64fcb068f3ae3b310aa22e55e63a. Cinco fichas/10 JSONs: giant_slaying, graceful, intricate, lacerating candidatos; magekilling parcial Lodestone. Evidência Malum Staff ampliada com AbstractBoltProjectileEntity, source VOODOO, tags e StaffAbilityData/atributos/config. Branch 78/136; global 1447/3115. Próximo Murderous, Mystic, Piercing, Vampiric, Vandalous. CI pendente; NO_MUTATION.

## Lote 25 — Staff atributos III

HEAD anterior 956c732b0dcea322647d12b41a0dffd10faf882a; main ec64060203ff64fcb068f3ae3b310aa22e55e63a. Cinco fichas/10 JSONs: Murderous, Piercing, Vampiric candidatos; Mystic/Vandalous parciais Lodestone. Branch 78/141; global 1447/3120. Próximo Violent, Wizarding e Staff melee mob_effect. CI pendente; NO_MUTATION.

## Lote 26 — Staff atributos IV

HEAD anterior b2900c6081f6489ec3d49b6f18261657ab40b1a2; main ec64060203ff64fcb068f3ae3b310aa22e55e63a. Seis fichas/12 JSONs: Violent, Agile, Ample, Capacious e Windswept candidatos; Wizarding parcial Lodestone. Fechada individualização de todos os perfis Staff attribute; gates e fórmulas charge pinadas. Branch 78/147; global 1447/3126. Próximo Staff melee mob_effect, depois ranged enchantment/mob_effect; promover candidatos após ledger. CI pendente; NO_MUTATION.

## Lote 27 — Staff melee efeitos

HEAD anterior 1acbf87c1076b2b6b64fd404cca700aac0fa4a9b; main ec64060203ff64fcb068f3ae3b310aa22e55e63a. Seis fichas/12 JSONs; candidatos bloodletting, caustic, elusive, omniscient, sophisticated, weakening. Branch 78/153; global 1447/3132. Próximo Staff ranged Prosperous, Acidic, Ensnaring, Fleeting, Grievous, Ivy Laced, Shulkers. CI pendente; NO_MUTATION.

## Lote 28 — Staff ranged efeitos

HEAD anterior 93b14cedc1a495e2dbc0300c0847ee25e3a29837; main ec64060203ff64fcb068f3ae3b310aa22e55e63a. Seis fichas/12 JSONs; candidatos acidic, ensnaring, fleeting, grievous, ivy_laced, shulkers. Snapshot, ENTITY impact, owner/alvo, gates e status nativos delimitados. Branch 78/159; global 1447/3138. Próximo Staff ranged enchantment Prosperous e publicação dos candidatos. CI pendente; NO_MUTATION.

## Lote 29 — Staff Prosperous e consolidação de candidatos

HEAD anterior e0cba8114f5278eb1337623f7e403e34c0e6368d; main ec64060203ff64fcb068f3ae3b310aa22e55e63a. Prosperous regular/ancient, Looting SINGLE, consulta atual do owner e loot, 2 JSONs; complemento dos quatro primeiros Staff (Executing/Festive/Berserking/Forceful) com fontes de dispatch e bolt. Branch 78/160; global 1447/3139. 29 candidatos Staff (33 perfis novos, quatro Lodestone parciais), não promovidos até ledger. Próximo publicar candidatos e conferir completude dos 282 JSONs affix na árvore, depois extra gem bonuses. CI pendente; NO_MUTATION.

### Publicação de 29 contratos Staff

HEAD anterior be45e99112feebe636c38060ff08f4ac44ca867a; main ec64060203ff64fcb068f3ae3b310aa22e55e63a. Ledger blob 94b0745480c5c31b74e0c7e690af80ffacd9507e. 29 certificados inscritos; compactação exclusivamente de whitespace/serialização de 122 registros preexistentes do manifesto compartilhado para transporte; comparação JSON dos 1447 registros anteriores, metadados e 29 novos confirmou igualdade de valores (1476 totais), sem edição de fichas alheias. Os 25 novos arquivos completos recuperados dos patches de criação com validação de contagem de linhas; quatro anteriores relidos no HEAD. Branch 107/160 certificados estáticos, 53 parciais/condicionados; global 1476/3139. Main 0 deste provider, global 8/164. Quatro perfis Staff dependentes do registro/base/clamp Lodestone continuam parciais. Adicionado callsite ThrowableProjectile.tick/ProjectileImpactEvent NeoForge. Próximo confrontar todos 282 recursos de affix com fichas e seguir extra gem bonuses. CI pendente no novo HEAD; sem merge parcial, NO_MUTATION.

### Lote 30 — cobertura affix e primeiro recorte extra gem bonuses

HEAD anterior ec1181157e5f79d7ba4204954052af38de9cb91a; main ec64060203ff64fcb068f3ae3b310aa22e55e63a. 141/141 pares regular/ancient mapeados para 141 fichas, 282 blobs source, sem promover certificações. Sete novas fichas de extensão de gemas stock, 12 recursos JSON Curios/Malum documentados integralmente, sem promover contratos até validar consumidor final. Evidência comum de seleção, conflitos, pureza e modifiers. Branch 107/167; global 1476/3146; main 8/164 providers. Próximo: 15 gemas stock restantes e 4 complementos próprios. NO_MUTATION, sem merge parcial.

### Lote 31 — extra gem bonuses, core e overworld

HEAD anterior 1398de01e5258d30544f9b2e57a748b687002115; 8 fichas novas, 12 recursos source integralmente documentados; cumulativo 15 fichas de extensão stock, 24 JSONs. Branch 107/175, global 1476/3154; main 8/164. Próximo: sete extensões stock restantes (9 JSONs) e quatro complementos das gemas próprias. Sem promoção semântica nem merge parcial. NO_MUTATION.

### Lote 32 — extra gem bonuses, dimensões e Twilight

HEAD anterior d1abcef6b75c44baae0075e92a81a2fbb10e6a75; 7 fichas novas, 9 recursos source integralmente documentados. Cumulativo 22 fichas de extensão stock, 33 JSONs. Branch 107/182, global 1476/3161; main 8/164. Próximo: quatro complementos das gemas próprias e validação dos consumidores. NO_MUTATION, sem merge parcial.

### Lote 33 — complementos Curios das quatro gemas próprias

HEAD anterior bac7b4dffab793c8ae5eb97d560a5edbf4a0d194; 4 JSONs adicionais inseridos em fichas existentes. Universo de recursos extra_gem_bonuses: 37/37 documentados, 22 fichas novas de extensão stock + 4 fichas próprias complementadas, sem duplicar gemas. 282/282 recursos affix mapeados. Branch 107/182; global 1476/3161; main 8/164. Pendente certificação das extensões, verificação dos consumidores finais e inventário de invaders/gear/loot/ demais mecânicas. Sem encerramento do provider nem merge parcial. NO_MUTATION.

### Lote 34 — validação da composição stock e candidatos

HEAD anterior 66a85a5575f02472826af214bb9abe18993c1948. Verificados os 22 JSONs base de Apotheosis 8.8.0 e 33 perfis extras: classes sem sobreposição no recorte stock, unique/min_purity e condições registrados. 13 candidatos com cadeia de consumo nativa ou Malum delimitada; ainda sem promoção de manifesto neste commit. 9 extensões stock restantes mantidas parciais. Acrescentados dispatch/socketing, AllStatsBonus, EnchantmentBonus, DamageReductionBonus e MobEffectBonus. Branch 107/182, global 1476/3161; próximo publicação dos 13 candidatos. NO_MUTATION.

### Publicação de 13 extensões de gemas

HEAD anterior f713abb1cf4a9319962bf45ef3d0bd3dc9a595a9; ledger blob 65a8e98a351738e9b478f28aec67c3f381da649f. 13 certificados de extensões stock inscritos; 63 entradas anteriores do manifesto compartilhado compactadas em whitespace/serialização, igualdade semântica JSON de todas as 1476 anteriores, metadados e 13 novas validada; 1489 entradas totais. Nenhuma ficha de provider alheio editada. Branch 120/182 (65,9%), global 1489/3161; main 8/164 providers integrais, zero deste provider. Nove extensões stock e quatro gemas próprias ainda parciais; Lodestone e gates Curios condicionados. Próximo: fechar demais consumidores elegíveis e roster invaders/gear/loot. NO_MUTATION, sem merge parcial; CI novo HEAD pendente.

## Lote — gear sets Ars Nouveau

Base main ec64060203ff64fcb068f3ae3b310aa22e55e63a; HEAD anterior 2366c08210eaac1f8270f288b2d65895c97b9564. Modlist pinada ebc94bc01367bcb02a0364cfbfc33b4d4c6f78bd. Três perfis gear set (Arcanist, Battlemage, Sorcerer) individualizados e certificados no escopo de fonte; 3/53 recursos gear set analisados, sem contar slots ou itens de terceiros como novos objetos. Consumidores Placebo 9.9.2 e Apotheosis 8.8.0, registro dos itens Ars 5.14.0 e pesos/drop chance comprovados; [evidência](EVIDENCE-GEAR-SETS-0.2.4.2.md). Ledger blob 8714c88c81574060945afb0aa300009ff78b5703, igualdade JSON de todos os 1489 registros anteriores, metadados e 3 novos verificada. Branch 123/185 certificados observados, 62 parciais, global branch 1492/3164; main 0 certificados deste provider, global 8/164. CI no HEAD anterior: 30 checks retornados concluídos com sucesso; CI do novo HEAD pendente. Próximos: demais 50 gear sets, invaders e loot entries; consumidores pendentes já registrados. Sem merge parcial; NO_MUTATION, universo aberto.

## Lote — gear sets 4 a 13

Base main ec64060203ff64fcb068f3ae3b310aa22e55e63a; HEAD anterior 07d497aa8c614d840c1d59b2bc2e3374c07fbd05. 10 novos perfis, 6 condicionados, 2 parciais com target declarado, 2 gates a reconciliar; 0 recursos não obtidos. 13/53 recursos gear sets individualizados; IDs de slots, pesos, gates, drop chance e consumidores Placebo/Apotheosis registrados, sem fabricar prova de item registry. Denominador observado 185→195 pela inclusão de perfis independentes; branch 123/195 certificados, 72 parciais/condicionados, main 0; global branch 1492/3174, main 8/164. Ledger sem alteração. Próximo: demais gear sets e registro exato dos itens de targets instalados, invaders/loot. CI novo HEAD pendente, sem merge parcial, NO_MUTATION. [Mapa](EVIDENCE-GEAR-SETS-0.2.4.2.md).

## Lote gear sets 14–23

Base main ec64060203ff64fcb068f3ae3b310aa22e55e63a; HEAD anterior 830bf8133c5f6520538a5f33d80a22ddfffa31b0. 10 fichas novas, {"condicionado":10,"parcial":0,"gate a reconciliar":0}, 0 falhas; 23/53 gear sets individualizados. Branch 123/205, global branch 1492/3184, main 0 deste provider e 8/164 integrais global; denominador expandido pelos novos perfis, ledger preservado. Gates e hashes documentados. Próximo: gear sets restantes; corrigir classificação dos dois perfis Mekanism Tools anteriores conforme busca literal; registro Cataclysm/Deeper Darker; invaders/loot. CI novo HEAD pendente, NO_MUTATION, sem merge parcial.

## Lote gear sets 24–33

HEAD anterior 722094dcb133245df157adc68dbeb0a34a09659f; base main ec64060203ff64fcb068f3ae3b310aa22e55e63a. 10 fichas novas, {"condicionado":10,"parcial":0,"gate a reconciliar":0}. 33/53 gear sets individualizados. Branch 123/215; global branch 1492/3194; main 0 deste provider, 8/164 integrais global. Ledger preservado; CI do novo HEAD pendente; sem merge parcial, NO_MUTATION. Próximo: gear sets 34–53, comprovação dos targets instalados, invaders/loot.

## Lote gear sets 34–43

HEAD anterior 4d28c989be522b01db03421f73794787b3a207a0; base main ec64060203ff64fcb068f3ae3b310aa22e55e63a. 10 fichas novas, {"condicionado":10,"parcial":0,"gate a reconciliar":0}. 43/53 gear sets individualizados. Branch 123/225; global branch 1492/3204; main 0 deste provider, 8/164 integrais global. Ledger preservado; CI do novo HEAD pendente; sem merge parcial, NO_MUTATION. Próximo: gear sets 44–53, comprovação dos targets instalados, invaders/loot.

## Lote gear sets 44–53

HEAD anterior eead1379fa720204c2e4a54c066116eeac5b4887; base main ec64060203ff64fcb068f3ae3b310aa22e55e63a. 10 fichas novas, {"condicionado":9,"parcial":1,"gate a reconciliar":0}. 53/53 gear sets individualizados. Branch 123/235; global branch 1492/3214; main 0 deste provider, 8/164 integrais global. Ledger preservado; CI do novo HEAD pendente; sem merge parcial, NO_MUTATION. Próximo: comprovação dos targets instalados, invaders/loot e consumidores pendentes.

## Lote invaders Ars Nouveau

HEAD anterior f9782a84fb9bfde34650424eb63d77e424eaf35c; 6 JSONs de 204, 3 fichas novas (regular e Ancient), parâmetros exatos, registry Ars 5.14.0 e host/Placebo demonstrados em EVIDENCE-INVADERS-0.2.4.2.md. Tentativa de publicar junto ao ledger falhou no transporte h2; fichas candidatas preservadas separadamente, sem promoção indevida. Branch 123/238, global 1492/3217; main 0 deste provider e 8/164 integrais global. Próximo: inscrição dos 3 certificados regulares após validação do ledger, restante invaders/loot, consumidores e targets pendentes. NO_MUTATION, sem merge parcial.

## Publicação dos três certificados de invaders Ars

HEAD anterior 3c251fa974bcda28082bc0cbdb96abbeb21a2c88; base main ec64060203ff64fcb068f3ae3b310aa22e55e63a. Transporte h2 falhou três vezes para ledger acima de ~3.9M caracteres; resolvido compactando somente serialização/whitespace de 398 registros anteriores no manifesto compartilhado (sem mudanças de valores, fichas ou metadados). Comparados todos os 1492 registros prévios e metadados JSON, igualdade integral; ledger blob 4f3f105b748d32629030bde39f0f114b65389776, 1495 registros. 3 certificados regulares publicados; Ancient condicionado. Branch 126/238 (52.9%), 112 parciais/condicionados, global 1495/3217; main zero deste provider, 8/164 providers integrais. 6/204 recursos invader mapeados, 53/53 gear, 282/282 affix, 37/37 extra gem bonuses. Sem merge parcial, NO_MUTATION; CI novo HEAD pendente.

## Fechamento dos gear sets elegíveis na modlist declarada

HEAD anterior 26ff52596ea05070a9ccc4d51b397a4eb975b32c; 3 certificados (Black Steel, Resonarium, Warden) publicados; 2 gates Mekanism Tools reconciliados. 53/53 perfis documentados, 6/6 de targets declarados certificados de fonte, 47 condicionados. Ledger 07ceb412f6b8b637aab0d1a51a6ca6553b663998, 1498 registros, igualdade semântica dos 1495 anteriores e metadados. Branch 129/238, 109 parciais/condicionados, global 1498/3217; main zero deste provider, 8/164 integrais global. Sem merge parcial, CI novo HEAD pendente. Próximo invaders/loot, demais consumidores.

## Lote invaders Deeper and Darker

HEAD anterior 651d0c5be8977758692602d4986579b85302533a; 6 recursos regulares/Ancient em 3 fichas novas, 3 certificados regulares; 12/204 invader JSONs individualizados. Registry, bases e dimensão target 1.4.1 pinados, data map addon e consumidores host. Ledger ea11833261be7d5e6750926c62c609f12165a893, 1501 registros, 1498 anteriores e metadados iguais. Branch 132/241, 109 parciais/condicionados; global branch 1501/3220; main zero deste provider e 8/164 integrais global. Sem merge parcial, CI novo HEAD pendente, NO_MUTATION.

## Invaders Cataclysm lote 1

HEAD anterior c95f312b01f4cc944afa4b968c1431c0007ee120; 10 JSONs (7 regulares, 3 Ancient) em 7 fichas e certificados regulares. 22/204 invader JSONs individualizados. Registry, herança Monster e bases target 3.33 pinados. Ledger 5ec4a93bde47532dc0e943a5095713f290db1a9f, igualdade dos 1501 certificados anteriores/metadados. Branch 139/248, 109 parciais/condicionados; global branch 1508/3227; main zero deste provider, 8/164 integrais global. Sem merge parcial, CI novo HEAD pendente. Próximo: demais 19 Cataclysm JSONs e outros targets.

## Invaders Cataclysm lote 2 — 09/12/2026

HEAD anterior bd9c28a193218529adce8c9e614f8200583eb2ee; main ec64060203ff64fcb068f3ae3b310aa22e55e63a. 8 JSONs em 5 fichas, 5 certificados regulares, 3 variantes Ancient condicionadas. 30/204 invader JSONs individualizados. Branch 144/253 certificados observados, 109 parciais/condicionados; global branch 1513/3232, main 0 deste provider e 8/164 integrais global. Preservação semântica dos 1508 registros anteriores e metadados verificada. HEAD anterior 60 checks retornados success; CI novo HEAD pendente. Próximo Endermaptera, Koboleton, demais Cataclysm. Sem merge parcial, NO_MUTATION.

## Invaders Cataclysm lote 3 — 09/12/2026

HEAD anterior b68aad2d55f55de4b8755c057b1afec953c8ef86; main ec64060203ff64fcb068f3ae3b310aa22e55e63a. 11 JSONs em 8 fichas, 6 certificados regulares, 2 perfis CREATURE parciais, 3 variantes Ancient condicionadas. 41/204 invader JSONs individualizados, 29/29 Cataclysm. Branch 150/261 certificados observados, 111 parciais/condicionados; global branch 1519/3240, main 0 deste provider e 8/164 integrais global. Preservação semântica dos 1513 registros anteriores e metadados verificada. CI novo HEAD pendente. Próximo: perfis pet, demais famílias invader e loot/consumidores. Sem merge parcial, NO_MUTATION.

## Complemento pet — 09/12/2026

HEAD anterior 385708b3dca30f5a18fcc281c5359b66230a88c5; base ec64060203ff64fcb068f3ae3b310aa22e55e63a. Duas fichas CREATURE complementadas com owner/tame, config e fórmulas, slots/inventário, comportamento ofensivo, NBT e pickup/release via balde. Lacuna residual: serialização exata de NeoForgeData na rota herdada de Bucketable/MobBucketItem/Entity da versão 21.1.250; revisão da branch 1.21.1 não promovida a prova de versão. Sem novos certificados, branch 150/261, main zero, global branch 1519/3240 e main 8/164. Avançar demais famílias invader; sem merge parcial, NO_MUTATION.

## Invaders Aether — 09/12/2026

HEAD anterior bf02d912d09e5969d6ac7aa4a8502efc8b5d11e6; base ec64060203ff64fcb068f3ae3b310aa22e55e63a. 10 JSONs em seis novas fichas condicionadas à presença de Aether; quatro variantes Ancient também condicionadas. 51/204 invader JSONs individualizados. Branch 150/267 certificados observados, 117 parciais/condicionados; global branch 1519/3246, main zero deste provider e 8/164 integrais global. Ledger preservado. Próximo Alex's Caves Continued, Alex's Mobs Continued e demais famílias. Sem merge parcial, NO_MUTATION; CI novo HEAD pendente.

## Invaders Alex's Caves lote 1 — 09/12/2026

HEAD anterior 31ccf7f9d5aac910e2bb5d4b7d4d4a5bab16634a; base ec64060203ff64fcb068f3ae3b310aa22e55e63a. 10 JSONs em seis novas fichas parciais, evidência exata de classes/loot do artifact 11202366754; falta registry/atributos target. 61/204 invader JSONs individualizados. Branch 150/273 certificados observados, 123 parciais/condicionados; global branch 1519/3252, main zero deste provider e 8/164 integrais global. Ledger preservado. Próximo Ferrouslime e seguintes. Sem merge parcial, NO_MUTATION; CI novo HEAD pendente.

## Alex's Caves lote 2 e correção CI — 09/12/2026

HEAD anterior 85e436526707200ad0cabcf2abd150c2a4a04c0c; correção de ordenação por path e barra floor publicada nesse HEAD após logs 148714401822/148714402011/148714401812 apontarem exclusivamente drift do INDEX do provider. 10 JSONs em 8 novas fichas; 71/204 invaders mapeados; branch 150/281, global 1519/3260; main 0 deste provider, 8/164 integrais na base ec64060203ff64fcb068f3ae3b310aa22e55e63a. Sem novos certificados; CI pendente; NO_MUTATION. Próximo Teletor e demais Alex's Caves.

## Alex's Caves lote 3 — 09/12/2026

HEAD anterior 591856b05cd911441d4751b6e068acc4f0ef57e7; 10 JSONs em 6 novas fichas; 81/204 invaders mapeados; branch 150/287, global 1519/3266; main 0 deste provider, 8/164 integrais na base ec64060203ff64fcb068f3ae3b310aa22e55e63a. 30/30 Alex's Caves JSONs. Sem novos certificados; CI pendente; NO_MUTATION. Próximo Alex's Mobs.

## Alex's Mobs lote 1 — 09/12/2026

HEAD anterior 960ac4e1855ba7ee6c5cf877e2ef3e9afa7f79dd; 10 JSONs em 7 novas fichas; 91/204 invaders mapeados; branch 150/294, global 1519/3273; main 0 deste provider, 8/164 integrais na base ec64060203ff64fcb068f3ae3b310aa22e55e63a. Sem novos certificados; CI pendente; NO_MUTATION. Próximo Grizzly Bear e demais Alex's Mobs.

## Alex's Mobs lote 2 — 09/12/2026

HEAD anterior 8d5b0b32b4b56239e8e49843a6181b425ec35fe5; 12 JSONs em 8 novas fichas; 103/204 invaders mapeados; branch 150/302, global 1519/3281; main 0 deste provider, 8/164 integrais na base ec64060203ff64fcb068f3ae3b310aa22e55e63a. 22/22 Alex's Mobs JSONs. Sem novos certificados; CI pendente; NO_MUTATION. Próximo Allthemodium e demais famílias.

## Allthemodium lote 1 — 09/12/2026

HEAD anterior 3bc9bf63b3fc3805980e2a221d6e07fc868f075e; 12 JSONs em 6 fichas condicionadas, 115/204 invaders mapeados. Branch 150/308, global 1519/3287; main 0 deste provider, 8/164 integrais na base ec64060203ff64fcb068f3ae3b310aa22e55e63a. Gate não instalado; NO_MUTATION, CI pendente. Correção do index HEAD 85e436526707200ad0cabcf2abd150c2a4a04c0c comprovada por workflow 48419907877 success. Próximo Piglin Brute.

## Allthemodium lote 2 — 09/12/2026

HEAD anterior 8b1e39c9a4049848292237270ef061369e23e826; 12 JSONs em 6 fichas condicionadas, 127/204 invaders mapeados. Branch 150/314, global 1519/3293; main 0 deste provider, 8/164 integrais na base ec64060203ff64fcb068f3ae3b310aa22e55e63a. Gate não instalado; NO_MUTATION, CI pendente. Próximo Zombie e Zombified Piglin.

## Allthemodium lote 3 — 09/12/2026

HEAD anterior ba4fb1dcd969d83ff636a6634ecce2f4d89ff504; 4 JSONs em 2 fichas condicionadas, 131/204 invaders mapeados. Branch 150/316, global 1519/3295; main 0 deste provider, 8/164 integrais na base ec64060203ff64fcb068f3ae3b310aa22e55e63a. 28/28 Allthemodium, gates não instalados; NO_MUTATION, CI pendente. Próximo Born in Chaos.

## Born in Chaos lote 1 — 09/12/2026

HEAD anterior 63bb89ac04bb1fb74915deb03200536e8cdc344f; 10 JSONs em 8 fichas parciais, 141/204 invaders mapeados. Branch 150/324, global 1519/3303; main 0 deste provider, 8/164 integrais na base ec64060203ff64fcb068f3ae3b310aa22e55e63a. Registry/atributos wiring comprovados via artefato, bases pendentes; NO_MUTATION, CI pendente. Próximo Krampus e demais.

## Born in Chaos lote 2 — 09/12/2026

HEAD anterior 1b8e146d9a7ce7bfbf30ff850083de181e5b63fb; 9 JSONs em 7 fichas, 150/204 invaders mapeados. Branch 150/331, global 1519/3310; main 0 deste provider, 8/164 integrais na base ec64060203ff64fcb068f3ae3b310aa22e55e63a. Registry/atributos wiring comprovados via artefato, bases pendentes; NO_MUTATION, CI pendente. Próximo Skeleton Thrasher e demais.

## Born in Chaos lote 3 — 09/12/2026

HEAD anterior 90ce671aeb3bf7065311a3134b460ff6c96007db; 7 JSONs em 5 fichas, 157/204 invaders mapeados. Branch 150/336, global 1519/3315; main 0 deste provider, 8/164 integrais na base ec64060203ff64fcb068f3ae3b310aa22e55e63a. 26/26 Born in Chaos. Registry/atributos wiring comprovados via artefato, bases pendentes; NO_MUTATION, CI pendente. Próximo Eternal Starlight e demais.

## Eternal Starlight lote 1 — 09/12/2026

HEAD anterior 8fb087d18249b959d6692c064689e44160730447; 11 JSONs em 7 fichas condicionadas, 168/204 invaders mapeados. Branch 150/343, global 1519/3322; main 0 deste provider, 8/164 integrais na base ec64060203ff64fcb068f3ae3b310aa22e55e63a. Gate não instalado; NO_MUTATION, CI pendente. Próximo Thirst Walker e demais famílias.

## Eternal Starlight e Friends & Foes — 09/12/2026

HEAD anterior 019da24bf923110b8145ff1891126305a811ad35; 8 JSONs em 4 fichas condicionadas, 176/204 invaders mapeados. Branch 150/347, global 1519/3326; main 0 deste provider, 8/164 integrais na base ec64060203ff64fcb068f3ae3b310aa22e55e63a. 13/13 Eternal Starlight e 6/6 Friends & Foes. Gates não instalados; NO_MUTATION, CI pendente. Próximo Mowzie's Mobs.

## Invaders Mowzie's Mobs — 09/12/2026

HEAD anterior 7db2f96db8e402c2a7277369cf8df917758eaecf; base ec64060203ff64fcb068f3ae3b310aa22e55e63a. 6 JSONs em 4 fichas parciais; 182/204 invader JSONs mapeados. Branch 150/351, global 1519/3330; main zero deste provider e 8/164 integrais na base. Ledger preservado. Próximo Bumblezone, Twilight Forest e Undergarden; sem merge parcial, NO_MUTATION; CI novo HEAD pendente.

## Invaders Bumblezone e Twilight Forest — 09/12/2026

HEAD anterior c850af2b6718c30fbd8299c01ea526887f1937d7; base ec64060203ff64fcb068f3ae3b310aa22e55e63a. 7 JSONs em 6 fichas condicionadas; 189/204 invader JSONs mapeados. Branch 150/357, global 1519/3336; main zero deste provider e 8/164 integrais na base. Ledger preservado. Próximo Undergarden; sem merge parcial, NO_MUTATION; CI novo HEAD pendente.

## Invaders Undergarden lote 1 — 09/12/2026

HEAD anterior 16f3b170b0f1a7ae7eed204e488706af8a11ab03; base ec64060203ff64fcb068f3ae3b310aa22e55e63a. 9 JSONs em 5 fichas condicionadas; 198/204 invader JSONs mapeados. Branch 150/362, global 1519/3341; main zero deste provider e 8/164 integrais na base. Ledger preservado. Próximo Rotbeast, Rotwalker, Sploogie, Stoneborn; sem merge parcial, NO_MUTATION; CI novo HEAD pendente.

## Invaders Undergarden lote 2 — 09/12/2026

HEAD anterior 52eeb92ecacfca1402c68548dc256dd086bc628d; base ec64060203ff64fcb068f3ae3b310aa22e55e63a. 6 JSONs em 4 fichas condicionadas; 204/204 invader JSONs mapeados por contagem cumulativa. Branch 150/366, global 1519/3345; main zero deste provider e 8/164 integrais na base. Ledger preservado. Próximo: confrontar inventário source, 397 recursos affix loot entries e consumidores/gates pendentes; sem merge parcial, NO_MUTATION; CI novo HEAD pendente.

## Affix loot entries — AE2 lote 1

HEAD anterior ca06ee3b55d3d321d435ae73b3aca3af7df1b66b; base ec64060203ff64fcb068f3ae3b310aa22e55e63a. Confronto da árvore source com INDEX confirma 204/204 invader recursos mapeados a 131 fichas, zero faltantes por path normalizado. Novo escopo: 397 loot entry IDs; 8/12 AE2 e 8/397 total documentados, condicionados. Evidência host e distinção de filtros explícitos/contextuais em EVIDENCE-AFFIX-LOOT-0.2.4.2.md. Branch 150/374, global 1519/3353; main zero deste provider e 8/164 integrais na base. Ledger preservado. Próximo quatro AE2 restantes, Aether; sem merge parcial, NO_MUTATION; CI novo HEAD pendente.

## Reuso Curios e colisão Twilight

HEAD anterior 82781fdf7adc4183a573a054b6a70fc5b295fb8b; base ec64060203ff64fcb068f3ae3b310aa22e55e63a. 11/11 loot entries Curios mapeadas a fichas existentes por ID, blob e parâmetros já registrados; sem duplicação de fichas/certificados. Cobertura loot 19/397 recursos (8 AE2 + 11 Curios). 46 IDs Twilight coincidem com host e todos os blobs diferem; 3 amostras confirmam constraint dimensional extra, sem generalizar os demais 43. Branch 150/374, global 1519/3353; main 0 deste provider e 8/164 integrais na base. Ledger preservado. Próximo quatro AE2 e Aether; NO_MUTATION, sem merge parcial. CI novo HEAD pendente.

## Affix loot entries — AE2 final e Aether lote 1

HEAD anterior 862670451cf379d26898d81c99f37cdbd9cff137; base ec64060203ff64fcb068f3ae3b310aa22e55e63a. 10 novas fichas condicionadas; 12/12 AE2, 6/55 Aether, 29/397 loot recursos mapeados (inclui 11 Curios reutilizados). Geradores AE2/Aether lidos, blobs JSON confrontados. Branch 150/384, global 1519/3363; main zero deste provider e 8/164 integrais na base. Ledger preservado. Próximo Aether gravitite_chestplate e seguintes. NO_MUTATION, sem merge parcial; CI novo HEAD pendente.

## Affix loot entries — Aether 55/55

HEAD anterior bed0bca7c9efeb99221d1088b768d213ed6ab040; base ec64060203ff64fcb068f3ae3b310aa22e55e63a. 55/55 JSONs Aether reconstruídos do gerador e SHA-1 Git confrontado com árvore; 49 novas fichas condicionadas, 6 preservadas. 78/397 loot recursos mapeados incluindo 11 Curios reutilizados. Branch 150/433, global 1519/3412; main zero deste provider e 8/164 integrais na base. Ledger preservado. Próximo Allthemodium e demais famílias. NO_MUTATION, sem merge parcial; CI novo HEAD pendente.

## Affix loot entries — Allthemodium a Deeper and Darker

HEAD anterior 4d0256c43fe52c7f7febf82cb5f26bcad8f222df; base ec64060203ff64fcb068f3ae3b310aa22e55e63a. 85 novos perfis; correspondência SHA-1 Git de candidatos dos geradores à árvore. Resultados: [{"family":"allthemodium","total":30,"matched":30,"miss":[]},{"family":"ars_nouveau","total":14,"matched":14,"miss":[]},{"family":"cataclysm","total":4,"matched":4,"miss":[]},{"family":"deep_aether","total":21,"matched":21,"miss":[]},{"family":"deeperdarker","total":16,"matched":16,"miss":[]}]. 163/397 loot recursos mapeados. Branch 150/518, global 1519/3497; main zero deste provider e 8/164 integrais na base. Ledger preservado. Próximo Eternal Starlight e Farmers Delight, leitura direta de eventuais não correspondentes e validação dos targets instalados. NO_MUTATION, sem merge parcial; CI novo HEAD pendente.

## Affix loot entries — Eternal Starlight e Farmer's Delight

HEAD anterior e96f43004bb039dfa32a81c151694d6b35bdd5e0; base ec64060203ff64fcb068f3ae3b310aa22e55e63a. 78 novos perfis; correspondência SHA-1 Git de candidatos dos geradores à árvore. Resultados: [{"family":"eternal_starlight","total":76,"matched":76,"miss":[]},{"family":"farmersdelight","total":4,"matched":2,"miss":["nether/diamond_knife","nether/netherite_knife"]}]. 241/397 loot recursos mapeados. Branch 150/596, global 1519/3575; main zero deste provider e 8/164 integrais na base. Ledger preservado. Próximo Mekanism Tools e demais famílias, leitura direta de eventuais não correspondentes e validação dos targets instalados. NO_MUTATION, sem merge parcial; CI novo HEAD pendente.

## Affix loot entries — Farmer's Delight restante, Mekanism Tools e Bumblezone

HEAD anterior 6d1b33173361d7e879ba7afb32a6cfc5f57e828e; base ec64060203ff64fcb068f3ae3b310aa22e55e63a. 76 novos perfis; correspondência SHA-1 Git de candidatos dos geradores à árvore. Resultados: [{"family":"farmersdelight","total":2,"matched":2,"miss":[]},{"family":"mekanismtools","total":62,"matched":62,"miss":[]},{"family":"the_bumblezone","total":12,"matched":12,"miss":[]}]. 317/397 loot recursos mapeados. Branch 150/672, global 1519/3651; main zero deste provider e 8/164 integrais na base. Ledger preservado. Próximo Undergarden e Twilight, leitura direta de eventuais não correspondentes e validação dos targets instalados. NO_MUTATION, sem merge parcial; CI novo HEAD pendente.

## Affix loot entries — inventário 397/397

HEAD anterior f2c67ca3b8313fce037f26285c5b9ca7c43ed2ee; base ec64060203ff64fcb068f3ae3b310aa22e55e63a. 34 fichas Undergarden condicionadas, 46 pares Twilight verificados por hash Git em ambos os repositórios, uma ficha de override (diferença exclusiva constraints.dimensions). 397/397 recursos loot mapeados, 340 perfis novos no namespace addon, 11 Curios reutilizados e 46 recursos host em uma regra; não duplicar objetos host. Branch 150/707, global 1519/3686; main zero deste provider e 8/164 integrais na base. Ledger preservado. Próximo comprovar registros e categorias dos 38 perfis loot com targets declarados (Ars 14, Cataclysm 4, Deeper and Darker 16, Farmer's Delight 4), demais consumidores/gates e universo de data maps/rarity/recipes/tags. Sem merge parcial, NO_MUTATION; CI novo HEAD pendente.

## Certificação loot — armaduras Ars, lote 1

HEAD anterior 30a7af28f2af6f350b9b296791c1a0358bf5b461; oito perfis Arcanist/Battlemage, registro e classe/slot stock em source 5.14.0 pinado. Branch 158/707; global 1527/3686; main 0 deste provider, global integral 8/164. NO_MUTATION; CI pendente.

## Certificação loot — Sorcerer e Resonarium

HEAD anterior 1c405878239ad9c539a01a1a6e312ecbbe52efd6; oito perfis, registro e classe/slot stock em source 5.14.0 e 1.4.1 pinados. Branch 166/707; global 1535/3686; main 0 deste provider, global integral 8/164. NO_MUTATION; CI pendente.

## Certificação loot — Warden

HEAD anterior 72b01900562033d6d6910fb31439c00cf47d08eb; quatro perfis de armadura Warden, registro e classe/slot stock em source 1.4.1 pinado. Branch 170/707; global 1539/3686; main 0 deste provider, global integral 8/164. NO_MUTATION; CI pendente.

## Rarity overrides — 09/12/2026

HEAD anterior 0bf21539510e7ce2dfbb225daffb4b014a926ec0; base ec64060203ff64fcb068f3ae3b310aa22e55e63a. ChatGPT: 28/28 JSONs diretamente recuperados, 14 categorias com variantes exclusivas, 14 novas fichas e certificados de fonte. Branch 184/721 (25,5%), 537 parciais/condicionados, global branch 1553/3700; main zero deste provider e 8/164 integrais na base. Denominador 707→721 por categoria independente. Ausência de gate Curios no JSON e piso NeoForge divergente documentados. [Matriz](EVIDENCE-RARITY-OVERRIDES-0.2.4.2.md). Ledger blob 210cf97ef5acd68d1fd5485cc8d1975a8a56942d, 350 registros anteriores compactados exclusivamente na serialização; igualdade de todos os 1539 valores anteriores e metadados validada. CI novo HEAD pendente; próximo: 18 loot perfis com targets instalados, data maps, salvaging, consumidores e fechamento de universo. NO_MUTATION, sem merge parcial.

## Data maps — 09/12/2026

HEAD anterior d51f77fe616f4dd683ff0762cd90583d3f8f540e; base ec64060203ff64fcb068f3ae3b310aa22e55e63a. Dois JSONs, seis regras de spawn e uma exclusão (dois seletores) individualizadas. Duas certificações estáticas: Otherside e exclusão de categoria; cinco dimensões condicionadas sem target confirmado. Branch 186/728 (25,5%), 542 parciais/condicionadas; global branch 1555/3707; main zero deste provider e 8/164 integrais na base. Denominador 721→728. [Evidência](EVIDENCE-DATA-MAPS-0.2.4.2.md). Ledger blob 1a3b8de79d576ffbc54923efc9c8b8d1fcbca9a9, 1553 registros anteriores e metadados semanticamente preservados. CI anterior 59 em fila; novo HEAD pendente. Próximo 18 loot perfis instalados, salvaging, consumidores e fechamento de universo. NO_MUTATION, sem merge parcial.

## Salvaging — targets declarados, lote 1

HEAD anterior be4a73f780a034a48eaf09719b92babfe341db5b; base ec64060203ff64fcb068f3ae3b310aa22e55e63a. 75 recursos identificados na árvore source, 12/75 JSONs recuperados diretamente e 12 certificados de fonte (Ars 3, Cataclysm 1, Deeper Darker 4, Malum 4). Registry de todos inputs/outputs confrontado nas versões declaradas; host menu, codec e automação auditados, incluindo divisão inteira de durabilidade. [Evidência](EVIDENCE-SALVAGING-0.2.4.2.md). Branch 198/740 (26,8%), 542 parciais/condicionadas; global branch 1567/3719; main zero deste provider, 8/164 integrais na base. Ledger blob 37cfb144f16a27503380cbad2246e3649ab2fb07, 1555 registros prévios e metadados preservados. CI anterior 59 pendentes; novo HEAD pendente. Próximo: 63 receitas restantes, 18 loot perfis instalados, consumidores e fechamento do universo. NO_MUTATION, sem merge parcial.

## Loot — Ars armas e Farmer's Delight

HEAD anterior 7f682cb93bfe2c3dd8a8233fe2b093f7fb792d4a; base ec64060203ff64fcb068f3ae3b310aa22e55e63a. Seis perfis de loot certificados (Ars 2, FD 4); registry e classe/action target e source NeoForge 21.1.250 identificado pelo changelog e merge #3461. [Evidência](EVIDENCE-LOOT-TARGET-CATEGORIES-0.2.4.2.md). Branch 204/740 (27,6%), 536 parciais/condicionadas; global branch 1573/3719; main zero deste provider, 8/164 integrais na base. Ledger blob 32261efbd36917539f176aba6cee518a6dddacea, 1567 registros prévios e metadados preservados. Próximo: Cataclysm/Deeper Darker 12 perfis, 63 salvaging restantes, demais consumidores e fechamento de universo. NO_MUTATION, sem merge parcial, CI novo HEAD pendente.

## Loot — Cataclysm e Deeper Darker

HEAD anterior e9260a9fb13ec030d2b2b30a6ee7e7a556faf639; base ec64060203ff64fcb068f3ae3b310aa22e55e63a. 9 certificados (pickaxe/shovel/sword em Black Steel/Resonarium/Warden); 3 axes registry confirmado na evidência compartilhada e fallback de categoria pendente por ausência de corpo vanilla createAttributes/compute. [Evidência](EVIDENCE-LOOT-TARGET-CATEGORIES-0.2.4.2.md). Branch 213/740 (28,8%), 527 parciais/condicionadas; global branch 1582/3719; main zero deste provider, 8/164 integrais na base. Ledger blob a0d95b810097c92dc114ea196fccdabe6ccdf6f5, 1573 registros anteriores e metadados preservados. Próximo: 3 axes, 63 salvaging restantes, consumidores e fechamento do universo. NO_MUTATION; CI novo HEAD pendente, sem merge parcial.

## Salvaging — AE2, Aether, Allthemodium

HEAD anterior 3e3e37bc1c0662f1a44a455ac5071a4349c7c76d; base ec64060203ff64fcb068f3ae3b310aa22e55e63a. 15 fichas condicionadas, dados JSON recuperados e vinculados aos blobs; nenhum certificado novo sem target declarado. Branch 213/755 (28.2%), 542 parciais/condicionadas; global branch 1582/3734; main zero deste provider, 8/164 integrais. Ledger intacto. 27/75 receitas individualizadas; 48 restantes. NO_MUTATION, sem merge parcial. CI a verificar no HEAD.

## Salvaging — Deep Aether, Eternal Starlight, Mekanism Tools

HEAD anterior 3649b36071b9d12d97765a60c8d5c0f02185560f; base ec64060203ff64fcb068f3ae3b310aa22e55e63a. 24 fichas condicionadas, JSONs e blobs; nenhum certificado novo sem target declarado. Branch 213/779 (27.3%), 566 parciais/condicionadas; global branch 1582/3758; main zero deste provider, 8/164 integrais. Ledger intacto. 51/75 receitas individualizadas; 24 restantes. NO_MUTATION, sem merge parcial. CI a verificar.

## Salvaging — Mekanism Tools e Twilight Forest

HEAD anterior d5ecc8bed927f61e1f86710e54c1482ef8379032; base ec64060203ff64fcb068f3ae3b310aa22e55e63a. 12 fichas condicionadas, JSONs e blobs; nenhum certificado novo sem target declarado. Branch 213/791 (26.9%), 578 parciais/condicionadas; global branch 1582/3770; main zero deste provider, 8/164 integrais. Ledger intacto. 63/75 receitas individualizadas; 12 restantes. NO_MUTATION, sem merge parcial. CI a verificar.

## Salvaging — Twilight Forest e Undergarden

HEAD anterior c6aeb1c4916c40c88714928f4d58ebc28eb450db; base ec64060203ff64fcb068f3ae3b310aa22e55e63a. 12 fichas condicionadas, JSONs e blobs; nenhum certificado novo sem target declarado. Branch 213/803 (26.5%), 590 parciais/condicionadas; global branch 1582/3782; main zero deste provider, 8/164 integrais. Ledger intacto. 75/75 receitas individualizadas; 0 restantes. NO_MUTATION, sem merge parcial. CI a verificar.

## Correção de CI — 09/12/2026

HEAD anterior 05b388cb91d805a41c952e00feb65fef717ec759; base ec64060203ff64fcb068f3ae3b310aa22e55e63a. Job [provider_index_consistency](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48440701557/job/148791290002) aponta exclusivamente rendered index drift do INDEX deste provider; logs de três checks de Alexs Caves confirmam mesma falha no checker final. 63 títulos condicionais de salvaging divergiam de friendly(card.stem) do gerador 4e1a49c5203e4eff836fa65bbf4aff5cc6e6047f. Corrigidos títulos para .title() com underscores/hífens convertidos em espaços, sem mudar status, links, contagens, ledger ou gates. Branch 213/803 (26,5%), 590 parciais/condicionadas; main 0 deste provider e global integral main 8/164. CI novo HEAD a verificar. Próximo: consumidores de afixos/gemas, mecânicas transversais, categorias e fechamento do universo aplicável. NO_MUTATION, sem merge parcial.

## Loot axes e projectile velocity — 09/12/2026

HEAD anterior 05f7a44232babe31c7607dae3d6254182de16bb5; base ec64060203ff64fcb068f3ae3b310aa22e55e63a. Quatro certificações estáticas novas: Black Steel Axe, Resonarium Axe, Warden Axe (fallback compute stock comprovado com source target/host, espelho vanilla 1.21.1 pinado e patches NeoForge) e Projectile Velocity (dois listeners independentes e markers diferentes, produto de multiplicadores em AbstractArrow elegível, persistência NeoForgeData). 38/38 loot profiles com targets anteriormente confirmados agora certificados. Branch 217/803 (27,0%), 586 parciais/condicionadas, global branch 1586/3782; main zero deste provider e 8/164 integrais na base. Ledger blob f2fa0e49fdce039b058da8588e4e173295b282a1, 1582 registros anteriores e metadados semanticamente preservados. Sem mudança de denominador. CI novo HEAD pendente; não presumir sucesso da correção do índice até check. Próximo: affixes/gems e consumers, enchanting stats, gear/invaders instalados e partição de escopo condicional. NO_MUTATION, sem merge parcial.

## Afixo de mana — 09/12/2026

HEAD anterior 1c61fd3b2847c05be5d3e289f66757a8fd776960; base ec64060203ff64fcb068f3ae3b310aa22e55e63a. Certificada cadeia final do afixo MAX_MANA de Ars Nouveau 5.14.0: atributo player, composição com modificador de config, evento de reserva, atualização do cap e persistência. 218/803 (27,1%), 585 parciais/condicionadas; global branch 1587/3782. Ledger 749f33aa171836104059cf1dc83bac198b47a9de, 1586 entradas preservadas. Main zero deste provider e 8/164 integrais na base. Próximo: gem Mana e consumidores restantes; CI do novo HEAD pendente. NO_MUTATION; sem merge parcial.

## Mana gem e Sculky — 09/12/2026

HEAD anterior 785d7042599a2fe0b5c0569b755e48a307b39437; base ec64060203ff64fcb068f3ae3b310aa22e55e63a. Gem Ars Mana: cadeia de atributos, cap/regen/dano/warding, freezing e dispatch/CD/pureza/sockets; Sculky: filtro de vibração e distinção de Warden targeting. Dois certificados estáticos novos, branch 220/803 (27.4%), 583 parciais/condicionadas; global branch 1589/3782 (42.0%), main zero deste provider e 8/164 integrais. Ledger b6c4f7c8106c25b352b7ad4f5ffca91581918693, 1587 entradas anteriores e metadados preservados. Repack físico do target Deeper and Darker não presumido idêntico; fonte pinada delimitada. NO_MUTATION; sem merge parcial. CI a verificar. Próximo: outros consumidores Malum/Curios, encantamentos e stats; particionar universo condicionado com prova de modlist.


## Partição documental — 09/12/2026

HEAD anterior 82920bc701e5fde67541d7a851ecaecd7779f75b; base ec64060203ff64fcb068f3ae3b310aa22e55e63a. [Evidência de aplicabilidade](EVIDENCE-APPLICABILITY-0.2.4.2.md): 493 candidatas condicionadas por gates positivos de dependências não listadas; 90 pendentes retidas no recorte potencial (310 = 220 + 90). 220/803 oficiais, main zero deste provider; 8/164 globais integrais. Ledger e índices sem mudança. Nenhum fechamento formal, nenhum descarte de ficha. Removida frase de pendência obsoleta da ficha Sculky já certificada; evidência e certificado preservados. CI novo HEAD a verificar. Próximo: 90 fichas retidas em ordem alfabética, cobertura de classes e gates; NO_MUTATION, sem merge parcial.

## Atributos Malum — 09/12/2026

HEAD anterior 6b250dc94283c74929eff122ce48c7caa7c5bef5; base ec64060203ff64fcb068f3ae3b310aa22e55e63a. 60/60 checks do HEAD anterior success. Cinco certificados novos: Malevolent, Scythe Proficiency (armor/Curios), Ward Capacity e Ward Integrity. Registro, dispatch, fórmulas, tags, state e oito recursos de conversão comprovados em source Malum 1.8.2. [Evidência](EVIDENCE-MALUM-ATTRIBUTES-1.8.2.md). Branch 225/803 (28,0%), 578 parciais/condicionadas; recorte potencial provisório 225/310 (85 pendentes), 493 candidatas condicionadas. Main zero deste provider; 8/164 integrais na base. Global branch 1594/3782. Ledger blob 76188a5a00c4da04122b95312bd4ecbfa08ee6a7, 1589 entradas anteriores semanticamente preservadas. CI do novo HEAD a verificar. Próximo: Lodestone atributos, enchanting stats, demais consumidores, gear/invaders e fechamento. NO_MUTATION, sem merge parcial.

## Consumidores Lodestone e correção CI — 09/12/2026

HEAD anterior 0f039c4ad304a3cbc35061cd3e17d2eec2c74c19; base ec64060203ff64fcb068f3ae3b310aa22e55e63a. Onze afixos certificados por registro e consumidores Lodestone 1.8.2/Malum 1.8.2, [evidência](EVIDENCE-LODESTONE-ATTRIBUTES-1.8.2.md). CI anterior falhou por rendered index drift (jobs 148842297935 e 148842298386); corrigida barra floor(20*n/d), sem mudar validadores. Branch 236/803 (29,4%), 567 parciais/condicionadas; recorte provisório 236/310 (74 pendentes), 493 candidatas condicionadas. Global branch 1605/3782; main zero deste provider, 8/164 integrais. Ledger 5619cde7c8a12a879def575edc3067f3cb10bd35, 1594 entradas anteriores semanticamente preservadas. CI novo HEAD a verificar. Próximo: gems, enchanting stats, gear/invaders, fechamento. NO_MUTATION, sem merge parcial.

## Bônus extra de gemas — 09/12/2026

HEAD anterior 7c16ee865fa54734b753699a8b409b3755a11ebd; base ec64060203ff64fcb068f3ae3b310aa22e55e63a. +4 certificados Ballast, Lightning, Lunar, Mageslayer por categorias stock/consumidores vanilla 1.21.1, NeoForge e Malum/Lodestone pinados. [Evidência](EVIDENCE-EXTRA-GEM-ATTRIBUTE-CONSUMERS-1.21.1.md). Provider_index_consistency no HEAD anterior passou (job 148847380717). Branch 240/803 (29,9%), 563 parciais/condicionadas; recorte provisório 240/310 (70 pendentes), 493 candidatas condicionadas. Global branch 1609/3782; main zero deste provider, 8/164 integrais. Ledger 23a6a72d478800444b8685f33d3787a55c59629c, 1605 entradas anteriores preservadas. CI novo HEAD a verificar. Próximo: encantamentos, demais gems, invaders. NO_MUTATION, sem merge parcial.

## Invaders Cataclysm — fechamento pets — 09/12/2026

HEAD anterior c6a7c8b21f11fac6de9ffc5b8b70a5dd7e64bd6b; base ec64060203ff64fcb068f3ae3b310aa22e55e63a. +2 certificados Ministrosity/Modern Remnant; falta de transporte de apoth.boss e apoth.boss.rarity na rota stock de balde demonstrada por NeoForge 21.1.250, espelho MC 1.21.1 e classes Cataclysm 3.33, sem inferir estado runtime. [Evidência](EVIDENCE-INVADERS-0.2.4.2.md). Branch 242/803 (30,1%), 561 parciais/condicionadas, recorte provisório 242/310 (68 retidas); 493 candidatas condicionadas. Global branch 1611/3782; main zero deste provider, 8/164 integrais. Ledger 933179cce61c00efad7191e812048861a6cde94a, 1609 entradas anteriores preservadas. CI novo HEAD a verificar. Próximo: demais invaders, gems e enchanting. NO_MUTATION, sem merge parcial.

## Reclaimed — 10/12/2026

HEAD anterior a517d835af92407537c667f261f608177b678782; base ec64060203ff64fcb068f3ae3b310aa22e55e63a. +1 certificado estático: consulta NeoForge 21.1.250, dispatcher HIGH do host, cap Mutable 255 e recovery Create 6.0.10 demonstrados. Branch 243/803 (30,3%), 560 parciais/condicionadas; recorte provisório 243/310 (67 retidas), 493 candidatas condicionadas. Global branch 1612/3782; main zero deste provider, 8/164 integrais na base. 1611 entradas prévias e metadados semanticamente preservados. CI HEAD anterior 61 success; CI novo HEAD a verificar. Próximo: Candle Holder, Double Skull, demais gems e invaders. NO_MUTATION, sem merge parcial.

## Molten Breach e stats — 10/12/2026

HEAD anterior fa8490f2cfd04faf8aff79c188d37eebb8a62d2c; base ec64060203ff64fcb068f3ae3b310aa22e55e63a. +1 certificado Molten Breach (dispatcher LOW, filtros FIRE/bypass, cadeia de gemas, limite negativo de slots Curios). Três fichas de stats complementadas com consumidor Apothic Enchanting 1.6.2; bloqueio de versões exatas Supplementaries/Amendments registrado, sem promoção. Branch 244/803 (30,4%), 559 parciais/condicionadas; recorte provisório 244/310 (66 retidas), 493 candidatas condicionadas. Global branch 1613/3782, main zero deste provider, 8/164 integrais. Ledger preserva semanticamente 1612 entradas anteriores e outros metadados. CI anterior gate provider_index_consistency success, demais checks ainda em execução na consulta. Próximo: extra gems Malum e invaders. NO_MUTATION; sem merge parcial.

## Bônus de Malum/AA — 10/12/2026

HEAD anterior 27888a64a7799f6b79cead1c4be862487c85b238; base ec64060203ff64fcb068f3ae3b310aa22e55e63a. +3 certificados Splendor, Earth, Inferno: Spirit Spoils, virtual EnchantmentBonus, Rebound, Capacitor, Spirit Plunder, Healing Received, Mining Speed e Life Steal. [Evidência](EVIDENCE-MALUM-GEM-CONSUMERS-1.8.2.md). Branch 247/803 (30,8%), 556 parciais/condicionadas; recorte provisório 247/310 (63 retidas), 493 candidatas condicionadas. Global branch 1616/3782, main zero deste provider, 8/164 integrais. Ledger 1613 entradas anteriores preservadas semanticamente. CI anterior provider_index_consistency success, demais jobs em execução na consulta. Próximo: Royalty, três gemas Malum e invaders. NO_MUTATION; sem merge parcial.

## Mowzie's Mobs — 10/12/2026

HEAD anterior 6d0275f62096a6a219dfb114c164a195243d2ef1; base ec64060203ff64fcb068f3ae3b310aa22e55e63a. +4 contratos (Naga, Umvuthana, Crane, Raptor), source oficial 1.8.2 pinada. Projectile Damage não alcança PoisonBall stock; finalizeSpawn/supporting entities não implementados no host; masks/NBT e cura fixa delimitados. Branch 251/803 (31,3%), recorte 251/310 (59 retidas), 493 candidatas condicionadas; global branch 1620/3782, main 0 individual deste provider, 8/164 integrais. Ledger preserva 1616 entradas. CI final a verificar. Próximo: Royalty, três gemas Malum e invaders Alex/Born in Chaos; stats de blocos bloqueados por versões exatas. NO_MUTATION, sem merge parcial.

## Gemas Malum — 10/12/2026

HEAD anterior b4cb8530064bad7052d2e3679538118207e96a0e; base ec64060203ff64fcb068f3ae3b310aa22e55e63a; PR #1366. CI anterior 59/59 workflows retornados success. +1 certificado Soul Stained (Ascension, Geas, Spirit Spoils, Scythe Proficiency e charge capacity). Etheric e Thief complementadas sem promoção: Fiery Embrace/Echoing Arcana e consumidores parciais; falta ressonância downstream e Iron's cooldown. [Evidência](EVIDENCE-MALUM-GEM-STATE-1.8.2.md). Branch 252/803 (31,4%), 551 parciais/condicionadas; recorte provisório 252/310 (58 retidas), 493 candidatas condicionadas; global branch 1621/3782, main 0 individual deste provider e 8/164 integrais na base. 1620 registros anteriores e metadados semanticamente preservados. Próximo: Royalty, consumidores de ressonância, invaders Alex/Born in Chaos; CI novo HEAD a verificar. NO_MUTATION, sem merge parcial.

## Royalty — 10/12/2026

HEAD anterior 5cc06bca0f08664f6d23afd1807ebe9af1b3b0bb; base ec64060203ff64fcb068f3ae3b310aa22e55e63a; PR #1366. +1 certificado Royalty, AllStatsBonus 31 atributos e consumidores por ID, 14 categorias Curios, unique/pureza e dois passes ARROW_VELOCITY. Modlist atual confirma Apotheosis #030 8.8.0; há fichas externas que indicam 8.9.0, por isso utilizadas somente evidências históricas 8.8.0. Sem alterar outro provider. Branch 253/803 (31,5%), 550 parciais/condicionadas; recorte provisório 253/310 (57 retidas), 493 candidatas condicionadas. Global branch 1622/3782, main 0 deste provider, 8/164 integrais na base. 1621 registros anteriores preservados semanticamente. CI novo HEAD a verificar. NO_MUTATION; sem merge parcial.

## Etheric e Thief — 10/12/2026

HEAD anterior dd11928d4a1e821f98cb0ccbee7f87d6c4f33b90; base ec64060203ff64fcb068f3ae3b310aa22e55e63a; PR #1366. +2 certificados Malum, 12 consumidores/callbacks de ressonância delimitados, coleta antes do gate de pickup, Iron's 3.16.4 fonte do bump de versão 3d6165c75f374e2924016201699f4aa1f573baea e softcap CDR; [evidência](EVIDENCE-MALUM-RESONANCE-1.8.2.md). Branch 255/803 (31,8%), 548 parciais/condicionadas; recorte provisório 255/310 (55 retidas), 493 candidatas condicionadas; global branch 1624/3782, main 0 individual deste provider e 8/164 integrais na base. 1622 registros anteriores e metadados preservados semanticamente. Próximo: invaders e blocos com dependências exatas; CI novo HEAD a verificar. NO_MUTATION, sem merge parcial.

## Extração residual — 10/12/2026

HEAD anterior eac2373c6632d2ee2a39521b28a304031e7bd86e; branch 255/803 e recorte provisório 255/310. Reconciliadas 493 candidatas e 55 retidas (52 invaders, três stats). Consulta a logs dos três auditores de artefato exato confirmou ausência de cobertura integral dos builders de entidade; acesso direto a CurseMaven nesta sessão falhou por DNS. Iniciada extração read-only única e delimitada das classes remanescentes, sem alteração de gates gerais nem do runtime. [Lista](RESIDUAL-TARGETS-0.2.4.2.md). CI e resultados ainda não comprovados. Sem merge parcial.

## Retomada — resultado de extração residual e Candle Holder — 10/12/2026

HEAD anterior af967c78e0d5ec4a4d594aaff55209c55f45a01f; base ec64060203ff64fcb068f3ae3b310aa22e55e63a. CI anterior 60/60 workflows success; auditor run 48595759071 5/5 jobs success. Todos cinco ZIPs baixados e digests verificados. +1 certificado Candle Holder por JAR alvo Supplementaries 4.1.4, getter/estado 1..4 e consumidor 1.6.2. Double Skull/Skull Candle complementados, sem promoção: getters herdados e invariantes nulos ainda pendentes. Branch 256/803 (31,9%), recorte provisório 256/310 (54 retidas, 493 candidatas condicionadas); global branch 1625/3782. Main zero do provider, 8/164 integrais na base. Preservação semântica dos 1624 certificados anteriores. Próximo: invaders com artefatos agora disponíveis; obter EnhancedSkullBlockTile. NO_MUTATION, sem merge parcial.

## Invaders Alex's Caves — lote 1 — 10/12/2026

HEAD anterior 7fada96f898970257085071bfcf58463d396b1f9; base ec64060203ff64fcb068f3ae3b310aa22e55e63a. +7 contratos estáticos (Brainiac, Corrodent, Gammaroach, Gossamer, Gummy Bear, Underzealot, Watcher); perfil Gossamer aponta para Gammaroach no JSON stock. JAR 1.0.10 e ZIP verificados, registry/builder e rotas relevantes delimitadas. Branch 263/803 (32,8%); recorte provisório 263/310 (47 retidas, 493 candidatas condicionadas); global branch 1632/3782, main 0 deste provider, 8/164 integrais na base. 1625 certificados anteriores preservados. Próximo: demais invaders e EnhancedSkullBlockTile. CI novo HEAD pendente. NO_MUTATION, sem merge parcial.

## Invaders Alex's Mobs — lote 1 — 10/12/2026

HEAD anterior 68c816a377ae5f2963d707cf601a5e2f990c4296; base ec64060203ff64fcb068f3ae3b310aa22e55e63a. +4 contratos (Bunfungus, Cosmaw, Dropbear, Warped Mosco), incluindo leituras de valor-base versus efetivo, cooldown/ataque por animação e limites de knockback. Corrigidas duas frases antigas de pendência já superadas no lote anterior, sem reabrir certificados. Branch 267/803 (33,3%), recorte provisório 267/310 (43 retidas, 493 candidatas condicionadas), global 1636/3782 na branch. 1632 certificados anteriores preservados. Main 0 deste provider; 8/164 integrais na base. CI novo HEAD pendente. NO_MUTATION, sem merge parcial.

## Retomada — correção do auditor e fronteiras Alex's Caves — 10/12/2026

HEAD anterior c0866ba82071bead4c5700764f0248fc45601b6c; base ec64060203ff64fcb068f3ae3b310aa22e55e63a; PR #1366. 59/60 workflows anteriores success, falha única no job 149428733867: regex de classe em Gossamer após revisão da ficha. Corrigido extrator read-only para lista fixa das classes efetivamente extraídas (ZIPs verificados) e dependências causalmente referenciadas, preservando gates/hash. Onze fichas parciais Alex's Caves receberam registry, builder, bases, dimensões e fronteiras de consumo; não promovidas sem os consumidores restantes. Branch 267/803, recorte provisório 267/310 (43 retidas), 493 candidatas condicionadas; global branch 1636/3782; main zero deste provider e 8/164 integrais na base. Ledger/índices de contagem intactos. Próximo: ler nova extração e concluir contratos elegíveis; demais Alex's Mobs/Born in Chaos e stats. NO_MUTATION; CI novo HEAD pendente, sem merge parcial.

## Lote Born in Chaos — 10/12/2026

10 fichas parciais receberam bases explícitas e callsites de procedures verificadas no ZIP 16429980798. Extração residual ampliada para procedures e classes internas de objetivos; corrigidos sintaxe do extrator e offset Vallumraptor 159 no commit 9c7b010. Sem certificados novos: 267/803; 267/310 no recorte. NO_MUTATION.

## Lote Born in Chaos — complemento

Mais 9 fichas com os parâmetros explícitos e callsites; 19/19 perfis retidos de Born in Chaos com bases e fronteiras, ainda parciais. Extrator ampliado para procedures residuais do segundo lote. Sem certificado novo ou alteração de contagens. Próximo: 11 perfis Alex's Mobs e consumidores extraídos. NO_MUTATION.

## Lote Alex's Mobs — 10/12/2026

11/11 perfis retidos complementados com bases explícitas e callsites/fronteiras do ZIP 16427748894. Extração seletiva ampliada para consumidores comprovados por referências no bytecode. 41 fichas parciais de invaders trabalhadas nesta sessão (11 Alex's Caves, 19 Born in Chaos, 11 Alex's Mobs); dois stats de skull restantes também precisam de consumidores. Contagens inalteradas: 267/803; 267/310 no recorte. CI reexecutada pela mudança de extrator, resultado pendente. NO_MUTATION.

## Checkpoint — fechamento das extrações residuais

Revisão oficial do release [CF 8483936](https://www.curseforge.com/minecraft/mc-mods/apothic-compats/files/8483936) confirma Maven apothic-compats-1188699:8483936. Download direto do CDN não disponível no ambiente desta sessão (DNS); acrescentado job read-only ao auditor existente, com guarda SHA-1 da modlist e comparação semântica de data/ contra fonte pinada, para fechar proveniência e inventário. Hashes SHA-256 já comprovados de Amendments/Supplementaries agora fixados no extrator. Não confundir execução pendente com resultado. 41 fichas de invaders complementadas, sem promover certificação. Próxima ação: verificar jobs do HEAD, baixar ZIPs, fechar as 43 fichas do recorte e só então validar partição de 493 candidatas/exclusões e gates. NO_MUTATION.

## Retomada — artefato exato, CI e três contratos N2

HEAD anterior dfb942782a29b35da65503ff18255826b5ef25f4; main ec64060203ff64fcb068f3ae3b310aa22e55e63a; PR #1366. Run 48635007187 passou; ZIPs do addon e três targets/Amendments conferidos; JAR addon SHA-256 a03cabe9638a810f214865d1c4ab22651895fb14a2b408bf6f49008af8875930 e 1107/1107 data idênticos byte a byte. CI geral anterior falhou Diff sanity (job 149468864909); 11 whitespace corrigidos em dfb9427. +3 certificados Double Skull, Skull Candle, Bone Imp. Branch 270/803, recorte provisório 270/310, 40 retidas, 493 candidatas condicionadas; global branch 1639/3782; main 0 deste provider, 8/164 integrais. Ledger preserva 1636 entradas anteriores e metadados; compactação somente serialização. Próximo: consumidores dos 40 invaders; validar CI e universo. NO_MUTATION, sem merge parcial.

## Alex's Caves — consumidores complementares

HEAD anterior 4401d6ed2de7cccc88fe2c3e742626456dbe138b; +2 certificados Caniac, Teletor; Ferrouslime complementado sem promoção (MobTarget3DGoal ainda não extraído). Teletor regular sem arma magnética stock porque Invader não chama finalizeSpawn, não confundir gear com entidade weapon; Caniac distinção entre dano spin escalável e dano fixo 3. Branch 272/803, recorte 272/310 (38 retidas); global branch 1641/3782; main zero deste provider, global integral 8/164. Ledger 1639 entradas anteriores preservadas. CI anterior em andamento; CI novo HEAD a verificar. NO_MUTATION.

## Alex's Mobs — Straddler

HEAD anterior d6494f2e445cd154de559d050bb7d9b478c389e3; +1 contrato N2 Straddler, goal e entidade Stradpole WaterAnimal, dano solicitado fixo 3, autoria parent UUID e fronteira Projectile, escudo condicional, sem consumo de munição. Branch 273/803, recorte provisório 273/310 (37 retidas), 493 candidatas condicionadas; global branch 1642/3782; main ec64060203ff64fcb068f3ae3b310aa22e55e63a, zero deste provider, 8/164 integrais. Ledger anterior preservado; CI novo HEAD a verificar. NO_MUTATION.

## Alex's Mobs — Guster

HEAD anterior 2bd6aa379d918895dbb0389a5bd651f21c503d01; +1 contrato N2 Guster, fórmulas lift, dano recebido de projectile, SandShot Entity não Projectile (2.5 fixo), autoria, filtros, timer e variantes. Branch 274/803, recorte provisório 274/310 (36 retidas), 493 candidatas condicionadas; global branch 1643/3782; main ec64060203ff64fcb068f3ae3b310aa22e55e63a, zero deste provider, 8/164 integrais. Ledger anterior preservado; CI novo HEAD a verificar. NO_MUTATION.

## Born in Chaos — dois contratos de melee e morte

HEAD anterior d41d20395002f990b5ee89a10ef962cca1b43676; +2 contratos N2 Fallen Chaos Knight e Zombie Bruiser, alcance fixo/LoS, atributos efetivos no ataque, resistência DROWN, MAGGOT condicional e fronteiras de spawn natural. Branch 276/803, recorte provisório 276/310 (34 retidas), 493 candidatas condicionadas; global branch 1645/3782; main ec64060203ff64fcb068f3ae3b310aa22e55e63a, zero deste provider, 8/164 integrais. Ledger anterior preservado; CI novo HEAD a verificar. NO_MUTATION.

## Extração residual complementar — dependências confirmadas

HEAD anterior 23ccbb2a61718b684f96aee35a667ca6307540d9; a auditoria das classes internas revelou procedures não contidas no ZIP Born in Chaos (GadflyAttackConditionProcedure, RainPProcedure, DreadHoundMirProcedure, SpidersMotherAtackCodisionProcedure) e consumers/seletores explicitamente referenciados por bytecode dos targets Alex's Caves e Alex's Mobs. Lista fixa ampliada no extrator existente, sem alterar digests nem promover fichas. Os artefatos do run 48635007187 permanecem válidos. Novo run deverá fornecer os corpos ausentes; falha de extração não é prova de ausência. Branch 276/803, recorte provisório 276/310, 34 retidas, 493 condicionadas, global branch 1645/3782, main zero deste provider e 8/164 integrais. NO_MUTATION.

## Born in Chaos — Lifestealer

HEAD anterior 91a1997907145e08e0039b556fc1493d85fbff1b; +1 N2 Lifestealer, transformação por HP efetivo, descarte mesmo sem spawn, alteração DARK_ICE, dano/alcance e predicado natural. ZIP anterior reutilizado e hash verificado; 803 linhas do índice reconciliadas com 493 candidatas únicas, sem interseção com certificados. Branch 277/803, recorte provisório 277/310 (33 retidas), 493 condicionadas; global branch 1646/3782; main ec64060203ff64fcb068f3ae3b310aa22e55e63a, zero deste provider, 8/164 integrais. Run complementar 48646622395 ainda em fila na verificação anterior; nenhum gate promovido. NO_MUTATION.

## Born in Chaos — Pumpkin Spirit e Door Knight

HEAD anterior 7d9a0f0baf72b2b0914806ea233126a63710e255; +1 N2 Pumpkin Spirit, categoria MONSTER/classe Animal, custo/cura por interação, persistência e transformação/descarte. Door Knight aprofundado sem promoção: consumidor de bloc/BLOCK_BREAK ainda não comprovado. Branch 278/803, recorte provisório 278/310 (32 retidas), 493 condicionadas; global branch 1647/3782; main ec64060203ff64fcb068f3ae3b310aa22e55e63a zero deste provider, 8/164 integrais. CI 48648811668 em fila na consulta anterior. Ledger anterior semanticamente preservado. NO_MUTATION.

## Alex's Caves — Ferrouslime, extração complementar

HEAD anterior 95fd4a0be151ff83f75f33c7279d82ff50b2765f; main ec64060203ff64fcb068f3ae3b310aa22e55e63a, modlist blob 5886f09c5e89dc556f402de26edd017e20c705be reconferidos. Run 48646622395 job alexscaves success, ZIP 16459236042 conferido; +1 N2 Ferrouslime pela fronteira MobTarget3DGoal. Branch 279/803, recorte provisório 279/310 (31 retidas), 493 condicionadas; global branch 1648/3782; main zero deste provider e 8/164 integrais. Ledger 1647 entradas anteriores preservadas. Outros jobs residuais e gates em fila na consulta anterior. NO_MUTATION.


## Alex's Caves — Grottoceratops e complemento de consumidores

HEAD anterior 2f74d1945ba3c9d80e08887fd34097e168f0061c; +1 N2 Grottoceratops com dano efetivo, retaliação, cura, efeitos de bloco e estado. Deep One / Knight / Mage e Magnetron aprofundados sem promover, inventário publisher reconciliado aritmeticamente com 803 fichas; dependências causais adicionais fixadas no workflow. Branch 280/803, 280/310 no recorte provisório (30 retidas), 493 condicionadas; global branch 1649/3782, main ec64060203ff64fcb068f3ae3b310aa22e55e63a, zero deste provider e 8/164 integrais. Ledger anterior preservado. NO_MUTATION; gates HEAD pendentes.


## Gorilla — consumidor de valor base

HEAD anterior b21eba474b3bade1d3dbb42197cc663c1927f688; +1 N2 Gorilla: dano base, resets silverback, charge e tame. Branch 281/803, recorte provisório 281/310 (29 retidas), 493 condicionadas; global branch 1650/3782; main ec64060203ff64fcb068f3ae3b310aa22e55e63a, zero deste provider e 8/164 integrais. Gates HEAD pendentes. Ledger anterior preservado. NO_MUTATION.


## Cinco complementos sem promoção

HEAD anterior 29166b3e0d4f9bbf4cbc79bc5941856c6aecee96; Tremorsaurus, Skreecher, Zombie Lumberjack, Skeleton Thrasher, Supreme Bonescaller aprofundados por ZIPs SHA-exatos; fronteiras pendentes explicitadas nas fichas. 281/803 N2 na branch, 281/310 no recorte provisório, 29 retidas e 493 condicionadas; main ec64060203ff64fcb068f3ae3b310aa22e55e63a e 8/164 integrais. Ledger não alterado. NO_MUTATION.


## Skreecher e Zombie Lumberjack — artefatos complementares

HEAD anterior 654846fe680f0e275d29af47d885c37c058f64f4; +2 N2; ZIP 16457599953 e 16460836154, SHA-256 de ambos e hashes target conferidos. Branch 283/803, 283/310 recorte provisório, 27 retidas e 493 condicionadas, global branch 1652/3782; main ec64060203ff64fcb068f3ae3b310aa22e55e63a, zero deste provider e 8/164 integrais. Gates HEAD pendentes. NO_MUTATION. Ledger anterior preservado.


## Dread Hound — DOGTRUCE e seleção

HEAD anterior 945631945f8d03131aec071f389fadcff094b0e7; +1 N2 com gate DOGTRUCE no próprio mob, seleção de classes e predicado natural. Branch 284/803, recorte provisório 284/310 (26 retidas), 493 condicionadas, global branch 1653/3782. Main ec64060203ff64fcb068f3ae3b310aa22e55e63a, zero deste provider, 8/164 integrais. Gates HEAD pendentes; ledger anterior preservado. NO_MUTATION.


## Bloody Gadfly — aquisição e efeitos

HEAD anterior f3ac3b0c1547726c5cd4f43f60c8b9d142e08301; +1 N2 Bloody Gadfly (nome histórico da ficha Gladfly preservado), aquisição e efeito de regen no próprio mob, efeitos por baseTick/finalizeSpawn e limite host. Branch 285/803, recorte provisório 285/310 (25 retidas), 493 condicionadas, global branch 1654/3782. Main ec64060203ff64fcb068f3ae3b310aa22e55e63a, zero deste provider e 8/164 integrais. Gates HEAD pendentes. Ledger anterior preservado; NO_MUTATION.

## Lote Deep Ones — 10/12/2026

Base main ec64060203ff64fcb068f3ae3b310aa22e55e63a; HEAD pai 63632493b852b2ce8da50313789f75752bfe86ba. PR 1366. +1 N2 Deep One; Knight e Mage complementados sem promoção. Branch 286/803, recorte provisório 286/310 (24 retidas), 493 condicionadas sem exclusão formal, global branch 1655/3782. Main zero deste provider e 8/164 integrais. ZIP 16461689958 conferido; ACWorldData, altar, Submarine, BubbledEffect e consumers de mage documentados. Próximo: Knight/Mage, demais invaders retidas e delimitação das condicionadas. NO_MUTATION; CI do novo HEAD ainda não aferida. Ledger anterior preservado semanticamente.

## Lote Deep One Mage — 10/12/2026

Base main ec64060203ff64fcb068f3ae3b310aa22e55e63a; HEAD pai c364ca300077206b5f73d4b35138aaa562c89465, PR 1366. +1 N2 Mage; branch 287/803, recorte provisório 287/310 (23 retidas), 493 condicionadas; global branch 1656/3782; main zero deste provider e 8/164 integrais. Wave/WaterBolt lifecycle, parâmetros, owner e persistência fechados a partir do ZIP 16461689958. Ledger prévio preservado semanticamente. NO_MUTATION; CI novo HEAD ainda não aferida. Próximo: Knight, demais invaders e delimitação das condicionadas. Sem merge parcial.

## Retomada — Knight, Krampus Henchman e Dark Vortex (10/12/2026)

Base main ec64060203ff64fcb068f3ae3b310aa22e55e63a, HEAD pai 106da028262bd5f834bfa6b35a5427afbdcaff28, PR #1366. Modlist reconferida 0.2.4.2. CI HEAD pai 60/60 workflows retornados success. +2 N2 Knight e Krampus Henchman; Dark Vortex aprofundado sem promoção. Branch 289/803, recorte provisório 289/310 (21 retidas), 493 condicionadas, global branch 1658/3782. Main 0 deste provider, 8/164 integrais. ZIPs 16461689958 e 16460329718 SHA-exatos; tridente por espelho 1.21.1 pinado e patches NeoForge; nova extração StaffofBlindnessProjectileEntity no auditor existente. Sem alteração de gates. Próximo: demais invaders, efeito/projétil pendente e fechamento condicional. NO_MUTATION; CI novo HEAD a verificar, sem merge parcial.

## Lote Murmur / Rocky Roller — 10/12/2026

HEAD pai 3da1cdd817412c5a53415a17b5955ba8c4018e9f; main ec64060203ff64fcb068f3ae3b310aa22e55e63a; PR #1366. +1 N2 Murmur: cabeça autônoma, dano fixo, vínculo e redirecionamento de dano comprovados. Rocky Roller aprofundado, não promovido; efeito Earthquake ainda depende de extração. Branch 290/803, recorte provisório 290/310 (20 retidas), 493 condicionadas; global 1659/3782. Ledger anterior preservado semanticamente. Extração EffectEarthquake adicionada ao auditor existente sem alterar gates. NO_MUTATION, sem merge parcial; CI do novo HEAD a verificar.

## Lote Rocky Roller / Dark Vortex — 10/12/2026

HEAD pai a576fe600e1ad3a51f079bf3c56a12d7ba74957f; main ec64060203ff64fcb068f3ae3b310aa22e55e63a; PR #1366. +1 N2 Rocky Roller (Earthquake, AI, movimento e ramo de blocos), Dark Vortex aprofundado sem promoção (duas procedures do projétil). ZIPs 16467459860 e 16469915676 conferidos por SHA-256 e hashes target. Branch 291/803, recorte provisório 291/310 (19 retidas), 493 condicionadas; global 1660/3782; main zero deste provider, 8/164 integrais. Seleção de auditor complementada pelas duas procedures identificadas nos callsites. Sem merge parcial, NO_MUTATION; gates do novo HEAD a verificar.

## Lote Magnetron — 10/12/2026

HEAD pai 30a81a1bf1bbc0d41c1703a40be1486151c0c2bc; main ec64060203ff64fcb068f3ae3b310aa22e55e63a; PR #1366. +1 N2 Magnetron por fechamento multipart, ACMath e retorno de blocos (ZIP 16468193764). Ledger 1660 registros anteriores preservados semanticamente; branch 292/803, recorte provisório 292/310 (18 retidas), 493 condicionadas; global 1661/3782, main zero deste provider e 8/164 integrais. CI do novo HEAD pendente; sem merge parcial, NO_MUTATION.

## Lote Froststalker / Grizzly Bear — 10/12/2026 (UTC 11/12)

HEAD pai 4a9dfeb3b1ce3488ab14c29ebd9079b9dff68d2e; main ec64060203ff64fcb068f3ae3b310aa22e55e63a; PR #1366. +2 N2: Froststalker (tackle, melee, Ice Shard, liderança) e Grizzly Bear (animação, dano efetivo, owner, montaria e mitigação). ZIP 16467459860 SHA-256 reconferido localmente e hashes target iguais. Modlist blob 5886f09c5e89dc556f402de26edd017e20c705be, dossiê 1d8e494265afe7d32f293ec4ae27718bfb7e0746. Branch 294/803, recorte provisório 294/310 (16 retidas), 493 condicionadas; global 1663/3782; main zero deste provider, 8/164 integrais. Ledger anterior preservado semanticamente. CI pai observada 45 success, 13 in_progress, 2 queued; novo HEAD exige verificação. NO_MUTATION, sem merge parcial.

## Lote Dark Vortex / Zombie Clown — 10/12/2026 (UTC 11/12)

HEAD pai 713e88d60e26c286872e6fff203dffb12c10a5ac; main ec64060203ff64fcb068f3ae3b310aa22e55e63a; PR #1366. +1 N2 Dark Vortex: procedures de impacto/tick, autoria e multiplicadores AA distintos; Zombie Clown complementado sem promoção por efeito STIMULATINGSURGE pendente. ZIP 16471256759 SHA-256 e hashes target conferidos. Branch 295/803, recorte provisório 295/310 (15 retidas), 493 condicionadas; global branch 1664/3782; main zero deste provider, 8/164 integrais. Ledger anterior preservado semanticamente. NO_MUTATION; sem merge parcial; CI novo HEAD a verificar.

## Correção de consistência / reação Zombie Clown — 10/12/2026

HEAD pai 5adb903d0cadadf43d45545b47873f3b0ad29bb2. Corrigida coluna de certificado Dark Vortex no índice (ledger já certificado); esclarecido consumidor AA para IceShard que não deriva de Projectile. Seleção de auditor existente ampliada apenas para referências observadas a STIMULATION/STIMULATINGSURGE e registry; sem promoção do Zombie Clown. 295/803, 295/310 provisório, 493 condicionadas; sem alteração do ledger. CI novo HEAD pendente. NO_MUTATION.

## Vallumraptor — complemento sem promoção (10/12/2026)

HEAD pai 0a35caaeae2e6dbee82640a5b34aa403bb9b4873; combate, targeting, matilha, estado e transição tame demonstrados por ZIP 16468193764. AnimalLootChestsGoal/MobTargetItemGoal pendentes, acrescentados à seleção residual por referências exatas. Branch 295/803, 295/310 provisório, 15 retidas, 493 condicionadas. Ledger preservado. NO_MUTATION; sem merge parcial; CI a verificar.


## Retomada — Zombie Clown e aquisição Vallumraptor (10/12/2026, UTC 11/12)

HEAD pai 56b39945331cba98aa5dda4932db3dc5abb628e6; main ec64060203ff64fcb068f3ae3b310aa22e55e63a; PR #1366. CI pai 60 workflows retornados success, run residual 48681276491. ZIPs 16472466648 e 16472407047 SHA-256 calculados localmente e hashes target conferidos. +1 N2 Zombie Clown: registro, área, filtros, duração e consumidores STIMULATINGSURGE/STIMULATION fechados. Vallumraptor complementado com produtores de roubo e aquisição, sem promoção por predicados delegados residuais. Branch 296/803, 296/310 recorte provisório (14 retidas), 493 condicionadas; global branch 1665/3782; main zero deste provider, 8/164 integrais. Ledger anterior preservado semanticamente; NO_MUTATION, sem merge parcial; CI do novo HEAD a verificar.


## Lote residual — 10/12/2026 (UTC 11/12)

HEAD pai 42c88bf245ecd311013a20c4f62175baa7c164e2; main ec64060203ff64fcb068f3ae3b310aa22e55e63a; PR #1366. Mother Spider e Dire Hound Leader: parâmetros do goal melee e reação pré-dano, limiares de saúde, efeitos solicitados e tentativas de invocação comprovados no ZIP 16472466648. Fichas permanecem parciais por consumidores ausentes; seleção residual de 10 classes a partir de callsites e registry observados em ZIPs 16472466648 e 16472407047. Sem alterar hashes, gates, ledger ou índices. 296/803 N2, 296/310 recorte provisório (14 retidas), 493 condicionadas. CI nova a verificar. NO_MUTATION; sem merge parcial.


## Lote Alex’s Mobs — 10/12/2026 (UTC 11/12)

HEAD pai af9b180fd280cae379a087a8f18462f31207d53c; main ec64060203ff64fcb068f3ae3b310aa22e55e63a; PR #1366. ZIP 16473151880 SHA-256 local e hashes target conferidos. Crimson Mosquito, Enderiophage, Tarantula Hawk complementados com dano, autoria, duração/amp e efeitos solicitados, estado e bury, sem promoção; quatro classes referenciadas selecionadas no auditor existente. CI pai ainda sem workflows retornados na consulta; CI do novo HEAD a verificar. Branch 296/803, recorte provisório 296/310 (14 retidas), 493 condicionadas; global branch 1665/3782; main zero deste provider, 8/164 integrais. Ledger e índices intactos; NO_MUTATION, sem merge parcial.


## Retomada — Enderiophage / seletores Vallumraptor / Sting (11/12/2026 UTC)

HEAD pai bed4aafe06661d37e4cbc13f33c7c3f8c2612c15; main ec64060203ff64fcb068f3ae3b310aa22e55e63a; PR #1366. CI pai 60/60 workflows retornados success; run residual 48687505343. ZIPs 16476022113, 16475641422, 16475626048 obtidos e SHA-256/target conferidos. +1 N2 Enderiophage (registry, alvo, montagem, dano fixo, efeito terminal e novas entidades); Vallumraptor seletores e Tarantula Hawk Sting complementados sem promoção. Branch 297/803, 297/310 recorte provisório (13 retidas), 493 condicionadas; global branch 1666/3782; main zero deste provider, 8/164 integrais. Ledger anterior preservado semanticamente. CI novo HEAD pendente; NO_MUTATION, sem merge parcial.


## Lote Crimson Mosquito / Tarantula Hawk — 11/12/2026 UTC

HEAD pai c84ef71f549b20e6149c674056b77af3307ff0a7; main ec64060203ff64fcb068f3ae3b310aa22e55e63a; PR #1366. +2 N2 por ZIP 16476022113 SHA-256 conferido; targeting, estado, custo, dano, efeitos e consumidores delimitados. Correção de arredondamento global 44.1% (CI pai apontou index drift). 299/803, 299/310 recorte provisório (11 retidas), 493 condicionadas; global 1668/3782. Ledger anterior preservado. NO_MUTATION, sem merge parcial.


## Complemento Born in Chaos e seleção residual — 11/12/2026 UTC

HEAD pai 40059a0b6b8bb10e9c0bf4b6a4026b8bf33fafd2; PR #1366. ZIP 16475626048 SHA-256 conferido, projéteis/efeito BlockBreak delimitados até callsites ausentes; sete fichas parciais aprofundadas. Auditor existente ampliado por classes referenciadas e candidatos estreitos, hashes e gates intactos. 299/803, 299/310 recorte provisório, 11 retidas e 493 condicionadas; ledger sem alteração. Sem merge parcial, NO_MUTATION.


## Retomada — Tremorsaurus / Vallumraptor (11/12/2026 UTC)

HEAD pai 582fad3c76a0921f3f0c04cdbd8a4b964dd694d7; main ec64060203ff64fcb068f3ae3b310aa22e55e63a; PR #1366. Modlist/dossiê 5886f09c5e89dc556f402de26edd017e20c705be / 1d8e494265afe7d32f293ec4ae27718bfb7e0746 mantidos. CI pai 60/60 success; residual 48695217226, ZIPs 16479856762/16480050762/16478948051 hashes conferidos. +2 N2 com produtor de onFeedMixture, custo e montaria delimitados; 301/803, 301/310 provisório, 9 retidas/493 condicionadas; global branch 1670/3782; main zero deste provider, 8/164 integrais. Ledger preservado. NO_MUTATION, sem merge parcial.


## Retomada — Dire Hound Leader e consumidores residuais (11/12/2026 UTC)

HEAD pai 8548f386dc3d61414401a4984d030f23efc5694d; PR #1366; +1 N2 Dire Hound Leader, BLOCK_BREAK e seleção/natural/death fechados. Licowitch, Door Knight e Skeleton Thrasher receberam complemento sem promoção: caldeirão e helpers/annotation de score retidos. 302/803, 302/310 recorte provisório, 8 retidas/493 condicionadas. Global branch 1671/3782; main ec64060203ff64fcb068f3ae3b310aa22e55e63a, 8/164 integrais. NO_MUTATION, sem merge parcial; CI do novo HEAD pendente.


HEAD pai 066e4a7d4ec144dd2a63025259b356ce1ce92eaa; auditor residual existente ampliado apenas por callsites de caldeirão e helpers/annotations de score. Nenhuma modificação de gameplay ou gate; 302/803, 302/310 provisório, 8 retidas, 493 condicionadas. CI pendente.


## Retomada — Bonescallers (11/12/2026 UTC)

HEAD pai 8ae99cd276f29eba14787e03a390bc756fd77b59; +2 N2 Bonescaller e Supreme Bonescaller, goal ranged, projétil, Magic Depletion, reações e fase delimitados. Mother Spider complementada com death/spawn/targeting, retido consumidor COBWEB_COVER. 304/803, 304/310 provisório, 6 retidas/493 condicionadas; global branch 1673/3782; main 8/164 integrais, zero provider integrado. CI pendente; NO_MUTATION, sem merge parcial.


HEAD pai 0885f5f59b3fb10d14b7f76220d3bbfbe5720da3; Missionary e Sir Pumpkinhead complementados sem promoção; extração limitada por registry/fields para STUN/JAWATTACK/COBWEB_COVER/FEL_SOIL_DESTRUCTIBLE. 304/803, 304/310 provisório, 6 retidas/493 condicionadas. Sem alteração de ledger, sem merge parcial. CI pendente.

## Reparação da extração residual — 11/12/2026 UTC

HEAD pai `7a5c40784c293eb00415097bf65e6addea104e43`; PR #1366; base `ec64060203ff64fcb068f3ae3b310aa22e55e63a`. CI observada 58 success/2 failure: run 48699785584 sem jobs (YAML corrompido por duplicação de blocos na seleção de classes internas) e run 48699802454 Diff sanity (trailing whitespace em Missionary e Mother Spider). Restaurada estrutura do auditor anterior 066e4a7d4ec144dd2a63025259b356ce1ce92eaa, preservando os novos seletores, classes, evidência verbose e todos os hashes/gates. Removido whitespace final das duas fichas. Validação estrutural de unicidade e preservação dos guardas realizada; execução integral depende de CI do novo HEAD. 304/803 certificados, recorte provisório 304/310, seis retidas e 493 condicionadas; ledger inalterado. Próximo: obter artefatos residuais e validar os consumidores retidos. NO_MUTATION, sem merge parcial.

## Consumidores residuais — 11/12/2026 UTC

HEAD pai `1877a68c1078aa925f2c933205bd6a28bc72a06a`, main `ec64060203ff64fcb068f3ae3b310aa22e55e63a`. Run 48706933787 seis jobs success; ZIPs Born 16484253532 e Alex 16483174029 conferidos. Evidências para três promoções registradas em comentário 7609029317; tentativa atômica com ledger falhou por h2 protocol error, nenhuma promoção publicada. 304/803, 304/310 provisório. Missionary, Mother Spider e Sir Pumpkinhead complementados com consumidores; sete procedures selecionadas por callsite. NO_MUTATION, sem merge parcial. Próximo: recuperar novos ZIPs e publicar certificações sem perder evidências; CI pendente.

## Promoção de três contratos — 11/12/2026 UTC

HEAD pai `400256d021d4938f14a2ad22b428d70736855b75`; +3 certificados (Licowitch, Door Knight, Skeleton Thrasher); 307/803 (38,2%), recorte provisório 307/310 (99,0%), 493 condicionadas preservadas, 3 retidas: Missionary, Mother Spider, Sir Pumpkinhead. Global branch 1676/3782; main 8/164 integrais, zero provider integrado. CI do novo HEAD pendente. NO_MUTATION, sem merge parcial.

## Retomada — 11/12/2026 UTC

HEAD pai `966daf6ac93966fb5a1bbb2a757e4c8160864f16`; main `ec64060203ff64fcb068f3ae3b310aa22e55e63a`; modlist pinada e dossiê conferidos (blob 1d8e494265afe7d32f293ec4ae27718bfb7e0746). ZIP 16484463465 contém as sete procedures; SHA-256 conferido. +2 certificados Missionary e Mother Spider. 309/803 (38,5%), 309/310 provisório (99,7%), 493 condicionadas preservadas. Resta Sir Pumpkinhead: dois helpers do timer Fel Soil, selecionados por callsites exatos, sem relaxar guardas. Global main 8/164 integrais; provider main 0. CI pendente, sem merge parcial, NO_MUTATION.

## Fechamento N2 — 11/12/2026 UTC

HEAD pai 6b743d816ba91147c6b306a717512622de02996c; main ec64060203ff64fcb068f3ae3b310aa22e55e63a; CI do pai 60/60 success. Modlist Gustavaopere/neoforge-rpg-skilltree@ebc94bc01367bcb02a0364cfbfc33b4d4c6f78bd, blob 5886f09c5e89dc556f402de26edd017e20c705be; dossiê sem drift. ZIP 16486221686, SHA-256 81b30d4afd2bb853701f542a54183e25627aaa5d5a4f46a30819efff5d9dcdd5 conferido, dois helpers Fel Soil fechados; +1 certificado Sir Pumpkinhead. 310/310 aplicáveis (100%), 493 exclusões documentadas, 310/803 observados (38,6%). Manifesto applicable_scope publicado; partição, identidade e sete campos conferidos. Justificativas originais dos 309 certificados anteriores preservadas integralmente em EVIDENCE-CERTIFICATE-RATIONALES-0.2.4.2.md; compactação editorial apenas deste provider por erro h2 de transporte. Global branch 9/164 integrais, main 8/164 enquanto PR aberto. CI final pendente; não fazer merge até gates aprovados e main/modlist reconciliadas. NO_MUTATION, NOT_VERIFIED, NOT_TESTED.

## Reconciliação final — 11/12/2026 UTC

HEAD pai `b1e99f4d453751d77e2767f80a252dc1ecf80460`; main `130fdca6801d70fdd7c850558aca941387d1eaff` (merge #1321). Correção de whitespace em EVIDENCE-CERTIFICATE-RATIONALES publicada em `77675bb0693152c93356ac260f92839c7af7fba5`; CI anterior falhava somente por EOF. Reconciliados ledger e índice sem alteração semântica de registros de outros providers, via run [48838785063](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48838785063) success; 1525 certificados main preservados, +310 deste provider, 1835/3938 observados na branch, 10/164 providers integrais na branch vs 9/164 na main. Gerador: 610 índices, 1 alterado; verificação: 610 índices, 3938 fichas, 0 erros; diff sanity aprovado no merge. Workflow temporário de transporte removido no próprio merge; sem alteração de gates. Modlist e dossiê sem drift; 310/310 aplicáveis, 493 exclusões preservadas, 0 retidas, main 0 deste provider até merge. SHA-256 publisher conforme evidência existente. NO_MUTATION, NOT_VERIFIED, NOT_TESTED. Este checkpoint dispara CI normal do HEAD reconciliado; integração somente após aprovação dos gates e nova conferência de refs.
