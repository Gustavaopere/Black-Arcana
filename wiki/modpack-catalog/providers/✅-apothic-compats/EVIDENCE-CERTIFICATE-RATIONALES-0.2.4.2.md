# Justificativas originais dos certificados — Apothic Compats 0.2.4.2

Preservação textual integral dos sete campos reason dos 309 contratos já certificados no HEAD 6b743d816ba91147c6b306a717512622de02996c (manifesto PERK-READY-CERTIFICATIONS.json). Compactação editorial exclusiva do provider para contornar limite de transporte do conector; nenhuma mudança de estado, grau, versão, hash, caminho de prova, escopo individual, autoridade ou gate. As chaves abaixo são os caminhos relativos das fichas; cada valor corresponde ao campo original do manifesto. Os caminhos de evidência permanecem inalterados no manifesto ativo.

## affix-armor-attribute-abjured.md

- identity: JSON regular/Ancient, registro Lodestone e versões pinados.
- behavior: AttributeAffix, atributo efetivo e consumidor Lodestone/Malum delimitados.
- parameters: Magnitudes, operação, raridades, gates, faixa, fórmula e composição.
- targeting: Categoria/slot, portador, causing/alvo e filtros de dano.
- costs: Sem cast, mana ou cooldown próprio; custos e estados nativos.
- integration: Autoridade host/Lodestone/Malum, pontos observáveis, NO_MUTATION.
- validation: Blobs pinados; sem paridade binária, launch, QA ou config efetiva.

## affix-armor-attribute-adept.md

- identity: JSON regular/Ancient, registro Lodestone e versões pinados.
- behavior: AttributeAffix, atributo efetivo e consumidor Lodestone/Malum delimitados.
- parameters: Magnitudes, operação, raridades, gates, faixa, fórmula e composição.
- targeting: Categoria/slot, portador, causing/alvo e filtros de dano.
- costs: Sem cast, mana ou cooldown próprio; custos e estados nativos.
- integration: Autoridade host/Lodestone/Malum, pontos observáveis, NO_MUTATION.
- validation: Blobs pinados; sem paridade binária, launch, QA ou config efetiva.

## affix-armor-attribute-malevolent.md

- identity: Perfis JSON regular/Ancient pinados, versões e registro de atributo Malum comprovados.
- behavior: Cadeia nativa do atributo até consumidor final descrita na ficha e evidência compartilhada.
- parameters: Magnitudes, operação, nível, gates e fórmula do consumidor delimitados.
- targeting: Categoria/slot, portador e filtros do consumidor Malum.
- costs: Sem cast, mana ou cooldown próprio; estado/custos nativos delimitados.
- integration: Autoridade host/Malum, pontos observáveis, NO_MUTATION.
- validation: Source e blobs pinados, limites de configuração e paridade/QA registrados.

## affix-armor-attribute-mana.md

- identity: IDs integrais, release SHA-1 e blobs JSON regular/ancient pinados.
- behavior: AttributeAffix emite modificador; ManaUtil calcula cap e ManaCapEvents atualiza attachment.
- parameters: Magnitude por raridade, step, base, clamp, reserva e defaults stock documentados.
- targeting: Categorias armor/shield, gate mod_loaded e atributo registrado para player.
- costs: Sem custo/cast próprio; débito e regeneração nativos separados.
- integration: Authority e fronteira do atributo/cap/current; sem mutação duplicada.
- validation: Fonte pinada dos três providers, blobs e limites físicos explícitos.

## affix-armor-attribute-scythe-proficiency.md

- identity: Perfis JSON regular/Ancient pinados, versões e registro de atributo Malum comprovados.
- behavior: Cadeia nativa do atributo até consumidor final descrita na ficha e evidência compartilhada.
- parameters: Magnitudes, operação, nível, gates e fórmula do consumidor delimitados.
- targeting: Categoria/slot, portador e filtros do consumidor Malum.
- costs: Sem cast, mana ou cooldown próprio; estado/custos nativos delimitados.
- integration: Autoridade host/Malum, pontos observáveis, NO_MUTATION.
- validation: Source e blobs pinados, limites de configuração e paridade/QA registrados.

## affix-armor-attribute-ward-capacity.md

- identity: Perfis JSON regular/Ancient pinados, versões e registro de atributo Malum comprovados.
- behavior: Cadeia nativa do atributo até consumidor final descrita na ficha e evidência compartilhada.
- parameters: Magnitudes, operação, nível, gates e fórmula do consumidor delimitados.
- targeting: Categoria/slot, portador e filtros do consumidor Malum.
- costs: Sem cast, mana ou cooldown próprio; estado/custos nativos delimitados.
- integration: Autoridade host/Malum, pontos observáveis, NO_MUTATION.
- validation: Source e blobs pinados, limites de configuração e paridade/QA registrados.

## affix-armor-attribute-ward-integrity.md

- identity: Perfis JSON regular/Ancient pinados, versões e registro de atributo Malum comprovados.
- behavior: Cadeia nativa do atributo até consumidor final descrita na ficha e evidência compartilhada.
- parameters: Magnitudes, operação, nível, gates e fórmula do consumidor delimitados.
- targeting: Categoria/slot, portador e filtros do consumidor Malum.
- costs: Sem cast, mana ou cooldown próprio; estado/custos nativos delimitados.
- integration: Autoridade host/Malum, pontos observáveis, NO_MUTATION.
- validation: Source e blobs pinados, limites de configuração e paridade/QA registrados.

## affix-breaker-mob-effect-sculky.md

- identity: IDs integrais regular/ancient, blobs, registro SCULK_AFFINITY pinado.
- behavior: BreakEvent, MobEffectAffix e VibrationListenerMixin demonstram cadeia final.
- parameters: Step, duration, amp, stack limit, CDR e efeito booleano hasEffect documentados.
- targeting: Breaker mainhand, jogador, gate mod_loaded e sourceEntity LivingEntity.
- costs: Cooldown por receptor e ausência de cast/mana própria; quebra nativa.
- integration: Authority de efeito e listener; não duplicar proc nem suprimir todo GameEvent.
- validation: Target source 1.4.1 pinado, limites repack físico documentados; no QA.

## affix-curios-attribute-abjured.md

- identity: JSON regular/Ancient, registro Lodestone e versões pinados.
- behavior: AttributeAffix, atributo efetivo e consumidor Lodestone/Malum delimitados.
- parameters: Magnitudes, operação, raridades, gates, faixa, fórmula e composição.
- targeting: Categoria/slot, portador, causing/alvo e filtros de dano.
- costs: Sem cast, mana ou cooldown próprio; custos e estados nativos.
- integration: Autoridade host/Lodestone/Malum, pontos observáveis, NO_MUTATION.
- validation: Blobs pinados; sem paridade binária, launch, QA ou config efetiva.

## affix-curios-attribute-adamantine.md

- identity: IDs regular/ancient, versão, gate e SHA-1.
- behavior: Modificador nativo e consumidor final demonstrados.
- parameters: Operação, categorias, raridades e StepFunction.
- targeting: Portador em slot elegível; filtro Curios/host.
- costs: Passivo; sem mana, cooldown ou charges.
- integration: Authority nativa, condicionais e NO_MUTATION.
- validation: JSONs, source e consumidores 8.8.0/2.10.1 pinados.

## affix-curios-attribute-adept.md

- identity: JSON regular/Ancient, registro Lodestone e versões pinados.
- behavior: AttributeAffix, atributo efetivo e consumidor Lodestone/Malum delimitados.
- parameters: Magnitudes, operação, raridades, gates, faixa, fórmula e composição.
- targeting: Categoria/slot, portador, causing/alvo e filtros de dano.
- costs: Sem cast, mana ou cooldown próprio; custos e estados nativos.
- integration: Autoridade host/Lodestone/Malum, pontos observáveis, NO_MUTATION.
- validation: Blobs pinados; sem paridade binária, launch, QA ou config efetiva.

## affix-curios-attribute-aquatic.md

- identity: IDs regular/ancient, versão, gate e SHA-1.
- behavior: Modificador nativo e consumidor final demonstrados.
- parameters: Operação, categorias, raridades e StepFunction.
- targeting: Portador em slot elegível; filtro Curios/host.
- costs: Passivo; sem mana, cooldown ou charges.
- integration: Authority nativa, condicionais e NO_MUTATION.
- validation: JSONs, source e consumidores 8.8.0/2.10.1 pinados.

## affix-curios-attribute-berserking.md

- identity: IDs regular/ancient, versão, gate e SHA-1.
- behavior: Modificador nativo e consumidor final demonstrados.
- parameters: Operação, categorias, raridades e StepFunction.
- targeting: Portador em slot elegível; filtro Curios/host.
- costs: Passivo; sem mana, cooldown ou charges.
- integration: Authority nativa, condicionais e NO_MUTATION.
- validation: JSONs, source e consumidores 8.8.0/2.10.1 pinados.

## affix-curios-attribute-blessed.md

- identity: IDs regular/ancient, versão, gate e SHA-1.
- behavior: Modificador nativo e consumidor final demonstrados.
- parameters: Operação, categorias, raridades e StepFunction.
- targeting: Portador em slot elegível; filtro Curios/host.
- costs: Passivo; sem mana, cooldown ou charges.
- integration: Authority nativa, condicionais e NO_MUTATION.
- validation: JSONs, source e consumidores 8.8.0/2.10.1 pinados.

## affix-curios-attribute-destructive.md

- identity: IDs regular/ancient, versão, gate e SHA-1.
- behavior: Modificador nativo e consumidor final demonstrados.
- parameters: Operação, categorias, raridades e StepFunction.
- targeting: Portador em slot elegível; filtro Curios/host.
- costs: Passivo; sem mana, cooldown ou charges.
- integration: Authority nativa, condicionais e NO_MUTATION.
- validation: JSONs, source e consumidores 8.8.0/2.10.1 pinados.

## affix-curios-attribute-experienced.md

- identity: IDs regular/ancient, versão, gate e SHA-1.
- behavior: Modificador nativo e consumidor final demonstrados.
- parameters: Operação, categorias, raridades e StepFunction.
- targeting: Portador em slot elegível; filtro Curios/host.
- costs: Passivo; sem mana, cooldown ou charges.
- integration: Authority nativa, condicionais e NO_MUTATION.
- validation: JSONs, source e consumidores 8.8.0/2.10.1 pinados.

## affix-curios-attribute-fireproof.md

- identity: IDs regular/ancient, versão, gate e SHA-1.
- behavior: Modificador nativo e consumidor final demonstrados.
- parameters: Operação, categorias, raridades e StepFunction.
- targeting: Portador em slot elegível; filtro Curios/host.
- costs: Passivo; sem mana, cooldown ou charges.
- integration: Authority nativa, condicionais e NO_MUTATION.
- validation: JSONs, source e consumidores 8.8.0/2.10.1 pinados.

## affix-curios-attribute-graceful.md

- identity: IDs regular/ancient, versão, gate e SHA-1.
- behavior: Modificador nativo e consumidor final demonstrados.
- parameters: Operação, categorias, raridades e StepFunction.
- targeting: Portador em slot elegível; filtro Curios/host.
- costs: Passivo; sem mana, cooldown ou charges.
- integration: Authority nativa, condicionais e NO_MUTATION.
- validation: JSONs, source e consumidores 8.8.0/2.10.1 pinados.

## affix-curios-attribute-gravitational.md

- identity: IDs regular/ancient, versão, gate e SHA-1.
- behavior: Modificador nativo e consumidor final demonstrados.
- parameters: Operação, categorias, raridades e StepFunction.
- targeting: Portador em slot elegível; filtro Curios/host.
- costs: Passivo; sem mana, cooldown ou charges.
- integration: Authority nativa, condicionais e NO_MUTATION.
- validation: JSONs, source e consumidores 8.8.0/2.10.1 pinados.

## affix-curios-attribute-intricate.md

- identity: IDs regular/ancient, versão, gate e SHA-1.
- behavior: Modificador nativo e consumidor final demonstrados.
- parameters: Operação, categorias, raridades e StepFunction.
- targeting: Portador em slot elegível; filtro Curios/host.
- costs: Passivo; sem mana, cooldown ou charges.
- integration: Authority nativa, condicionais e NO_MUTATION.
- validation: JSONs, source e consumidores 8.8.0/2.10.1 pinados.

## affix-curios-attribute-ironforged.md

- identity: IDs regular/ancient, versão, gate e SHA-1.
- behavior: Modificador nativo e consumidor final demonstrados.
- parameters: Operação, categorias, raridades e StepFunction.
- targeting: Portador em slot elegível; filtro Curios/host.
- costs: Passivo; sem mana, cooldown ou charges.
- integration: Authority nativa, condicionais e NO_MUTATION.
- validation: JSONs, source e consumidores 8.8.0/2.10.1 pinados.

## affix-curios-attribute-lacerating.md

- identity: IDs regular/ancient, versão, gate e SHA-1.
- behavior: Modificador nativo e consumidor final demonstrados.
- parameters: Operação, categorias, raridades e StepFunction.
- targeting: Portador em slot elegível; filtro Curios/host.
- costs: Passivo; sem mana, cooldown ou charges.
- integration: Authority nativa, condicionais e NO_MUTATION.
- validation: JSONs, source e consumidores 8.8.0/2.10.1 pinados.

## affix-curios-attribute-lucky.md

- identity: IDs regular/ancient, versão, gate e SHA-1.
- behavior: Modificador nativo e consumidor final demonstrados.
- parameters: Operação, categorias, raridades e StepFunction.
- targeting: Portador em slot elegível; filtro Curios/host.
- costs: Passivo; sem mana, cooldown ou charges.
- integration: Authority nativa, condicionais e NO_MUTATION.
- validation: JSONs, source e consumidores 8.8.0/2.10.1 pinados.

## affix-curios-attribute-mana.md

- identity: IDs regular/ancient, versão, gate e SHA-1.
- behavior: Modificador nativo e consumidor final demonstrados.
- parameters: Operação, categorias, raridades e StepFunction.
- targeting: Portador em slot elegível; filtro Curios/host.
- costs: Passivo; sem mana, cooldown ou charges.
- integration: Authority nativa, condicionais e NO_MUTATION.
- validation: JSONs, source e consumidores pinados por revisão.

## affix-curios-attribute-murderous.md

- identity: IDs regular/ancient, versão, gate e SHA-1.
- behavior: Modificador nativo e consumidor final demonstrados.
- parameters: Operação, categorias, raridades e StepFunction.
- targeting: Portador em slot elegível; filtro Curios/host.
- costs: Passivo; sem mana, cooldown ou charges.
- integration: Authority nativa, condicionais e NO_MUTATION.
- validation: JSONs, source e consumidores pinados por revisão.

## affix-curios-attribute-mystic.md

- identity: JSON regular/Ancient, registro Lodestone e versões pinados.
- behavior: AttributeAffix, atributo efetivo e consumidor Lodestone/Malum delimitados.
- parameters: Magnitudes, operação, raridades, gates, faixa, fórmula e composição.
- targeting: Categoria/slot, portador, causing/alvo e filtros de dano.
- costs: Sem cast, mana ou cooldown próprio; custos e estados nativos.
- integration: Autoridade host/Lodestone/Malum, pontos observáveis, NO_MUTATION.
- validation: Blobs pinados; sem paridade binária, launch, QA ou config efetiva.

## affix-curios-attribute-oxygenated.md

- identity: IDs regular/ancient, versão, gate e SHA-1.
- behavior: Modificador nativo e consumidor final demonstrados.
- parameters: Operação, categorias, raridades e StepFunction.
- targeting: Portador em slot elegível; filtro Curios/host.
- costs: Passivo; sem mana, cooldown ou charges.
- integration: Authority nativa, condicionais e NO_MUTATION.
- validation: JSONs, source e consumidores pinados por revisão.

## affix-curios-attribute-regenerative.md

- identity: IDs regular/ancient, versão, gate e SHA-1.
- behavior: Modificador nativo e consumidor final demonstrados.
- parameters: Operação, categorias, raridades e StepFunction.
- targeting: Portador em slot elegível; filtro Curios/host.
- costs: Passivo; sem mana, cooldown ou charges.
- integration: Authority nativa, condicionais e NO_MUTATION.
- validation: JSONs, source e consumidores pinados por revisão.

## affix-curios-attribute-scythe-proficiency.md

- identity: Perfis JSON regular/Ancient pinados, versões e registro de atributo Malum comprovados.
- behavior: Cadeia nativa do atributo até consumidor final descrita na ficha e evidência compartilhada.
- parameters: Magnitudes, operação, nível, gates e fórmula do consumidor delimitados.
- targeting: Categoria/slot, portador e filtros do consumidor Malum.
- costs: Sem cast, mana ou cooldown próprio; estado/custos nativos delimitados.
- integration: Autoridade host/Malum, pontos observáveis, NO_MUTATION.
- validation: Source e blobs pinados, limites de configuração e paridade/QA registrados.

## affix-curios-attribute-spell-damaged.md

- identity: IDs regular/ancient, versão, gate e SHA-1.
- behavior: Modificador nativo e consumidor final demonstrados.
- parameters: Operação, categorias, raridades e StepFunction.
- targeting: Portador em slot elegível; filtro Curios/host.
- costs: Passivo; sem mana, cooldown ou charges.
- integration: Authority nativa, condicionais e NO_MUTATION.
- validation: JSONs, source e consumidores pinados por revisão.

## affix-curios-attribute-spiritual.md

- identity: IDs regular/ancient, versão, gate e SHA-1.
- behavior: Modificador nativo e consumidor final demonstrados.
- parameters: Operação, categorias, raridades e StepFunction.
- targeting: Portador em slot elegível; filtro Curios/host.
- costs: Passivo; sem mana, cooldown ou charges.
- integration: Authority nativa, condicionais e NO_MUTATION.
- validation: JSONs, source e consumidores pinados por revisão.

## affix-curios-attribute-stalwart.md

- identity: IDs regular/ancient, versão, gate e SHA-1.
- behavior: Modificador nativo e consumidor final demonstrados.
- parameters: Operação, categorias, raridades e StepFunction.
- targeting: Portador em slot elegível; filtro Curios/host.
- costs: Passivo; sem mana, cooldown ou charges.
- integration: Authority nativa, condicionais e NO_MUTATION.
- validation: JSONs, source e consumidores pinados por revisão.

## affix-curios-attribute-submerged.md

- identity: IDs regular/ancient, versão, gate e SHA-1.
- behavior: Modificador nativo e consumidor final demonstrados.
- parameters: Operação, categorias, raridades e StepFunction.
- targeting: Portador em slot elegível; filtro Curios/host.
- costs: Passivo; sem mana, cooldown ou charges.
- integration: Authority nativa, condicionais e NO_MUTATION.
- validation: JSONs, source e consumidores pinados por revisão.

## affix-curios-attribute-vampiric.md

- identity: IDs regular/ancient, versão, gate e SHA-1.
- behavior: Modificador nativo e consumidor final demonstrados.
- parameters: Operação, categorias, raridades e StepFunction.
- targeting: Portador em slot elegível; filtro Curios/host.
- costs: Passivo; sem mana, cooldown ou charges.
- integration: Authority nativa, condicionais e NO_MUTATION.
- validation: JSONs, source e consumidores pinados por revisão.

## affix-curios-attribute-vandalous.md

- identity: JSON regular/Ancient, registro Lodestone e versões pinados.
- behavior: AttributeAffix, atributo efetivo e consumidor Lodestone/Malum delimitados.
- parameters: Magnitudes, operação, raridades, gates, faixa, fórmula e composição.
- targeting: Categoria/slot, portador, causing/alvo e filtros de dano.
- costs: Sem cast, mana ou cooldown próprio; custos e estados nativos.
- integration: Autoridade host/Lodestone/Malum, pontos observáveis, NO_MUTATION.
- validation: Blobs pinados; sem paridade binária, launch, QA ou config efetiva.

## affix-curios-attribute-windswept.md

- identity: IDs regular/ancient, versão, gate e SHA-1.
- behavior: Modificador nativo e consumidor final demonstrados.
- parameters: Operação, categorias, raridades e StepFunction.
- targeting: Portador em slot elegível; filtro Curios/host.
- costs: Passivo; sem mana, cooldown ou charges.
- integration: Authority nativa, condicionais e NO_MUTATION.
- validation: JSONs, source e consumidores pinados por revisão.

## affix-melee-mob-effect-blasting.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Explosão no tick final ou consumo antecipado por Flare.
- parameters: Duração, amplificador, cooldown, stacking e fórmulas exatas.
- targeting: Dispatcher nativo, receptor vivo e categorias de item.
- costs: Sem mana/charges próprias; cooldown por receptor com CDR.
- integration: Consumidor Ars 5.14.0 e autoridade nativa, NO_MUTATION.
- validation: JSONs e corpos de source pinados; QA não testada.

## affix-melee-mob-effect-freezing.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Contador congelado por tick, ColdSnap e condição Hex.
- parameters: Duração, amplificador, cooldown, stacking e fórmulas exatas.
- targeting: Dispatcher nativo, receptor vivo e categorias de item.
- costs: Sem mana/charges próprias; cooldown por receptor com CDR.
- integration: Consumidor Ars 5.14.0 e autoridade nativa, NO_MUTATION.
- validation: JSONs e corpos de source pinados; QA não testada.

## affix-melee-mob-effect-mana-regen.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Modificador de regen, atributo composto, tick de mana e clamp.
- parameters: Duração, amplificador, cooldown, stacking e fórmulas exatas.
- targeting: Dispatcher nativo, receptor vivo e categorias de item.
- costs: Sem mana/charges próprias; cooldown por receptor com CDR.
- integration: Consumidor Ars 5.14.0 e autoridade nativa, NO_MUTATION.
- validation: JSONs e corpos de source pinados; QA não testada.

## affix-melee-mob-effect-shocking.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Dano lightning_bolt por equipamento energético e Pre de Ars.
- parameters: Duração, amplificador, cooldown, stacking e fórmulas exatas.
- targeting: Dispatcher nativo, receptor vivo e categorias de item.
- costs: Sem mana/charges próprias; cooldown por receptor com CDR.
- integration: Consumidor Ars 5.14.0 e autoridade nativa, NO_MUTATION.
- validation: JSONs e corpos de source pinados; QA não testada.

## affix-melee-mob-effect-snaring.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Modificador de movimento e evento de salto nativos.
- parameters: Duração, amplificador, cooldown, stacking e fórmulas exatas.
- targeting: Dispatcher nativo, receptor vivo e categorias de item.
- costs: Sem mana/charges próprias; cooldown por receptor com CDR.
- integration: Consumidor Ars 5.14.0 e autoridade nativa, NO_MUTATION.
- validation: JSONs e corpos de source pinados; QA não testada.

## affix-potato-cannon-attribute-agile.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Modificador draw_speed, consumidor AA, ausência de uso prolongado no tiro Create.
- parameters: Magnitudes, raridade, operação, StepFunction e pesos.
- targeting: Categoria, slot MAINHAND e portador/consumidor efetivo.
- costs: Atributo passivo, sem mana ou charges próprias; uso nativo.
- integration: Autoridade de execução original, limites de consumo e NO_MUTATION.
- validation: JSONs e consumidores da versão fixada; QA físico não testado.

## affix-potato-cannon-attribute-elven.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Modificador projectile_damage, consulta atual de owner na rota nativa.
- parameters: Magnitudes, raridade, operação, StepFunction e pesos.
- targeting: Categoria, slot MAINHAND e portador/consumidor efetivo.
- costs: Atributo passivo, sem mana ou charges próprias; uso nativo.
- integration: Autoridade de execução original, limites de consumo e NO_MUTATION.
- validation: JSONs e consumidores da versão fixada; QA físico não testado.

## affix-potato-cannon-attribute-windswept.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Modificador movement_speed do portador; não altera velocidade de munição.
- parameters: Magnitudes, raridade, operação, StepFunction e pesos.
- targeting: Categoria, slot MAINHAND e portador/consumidor efetivo.
- costs: Atributo passivo, sem mana ou charges próprias; uso nativo.
- integration: Autoridade de execução original, limites de consumo e NO_MUTATION.
- validation: JSONs e consumidores da versão fixada; QA físico não testado.

## affix-potato-cannon-enchantment-reclaimed.md

- identity: IDs regular/ancient, JSONs, release, versões e source pinados.
- behavior: GetEnchantmentLevelEvent, dispatcher HIGH, consumo Create e chance de recovery no projétil.
- parameters: StepFunction, cap 255 do Mutable, nível efetivo e fórmula de recuperação.
- targeting: Categoria potato cannon, stack consultada, primeiro projétil e gates do impacto.
- costs: Consumo de munição e desgaste nativos; recovery não cancela custos do tiro.
- integration: Autoridades NeoForge/Apotheosis/Create, nível transitório, sem mutação própria.
- validation: Source NeoForge 21.1.250, host 8.8.0, Create 6.0.10, espelho MC e mappings; sem paridade binária/QA.

## affix-potato-cannon-mob-effect-acidic.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Sundering AA e processamento de dano na fase de resistência.
- parameters: Duração, amplificador, cooldown, stacking e fórmulas exatas.
- targeting: Dispatcher de impacto, receptor vivo, categoria e snapshot.
- costs: Sem mana/charges próprias; cooldown por receptor com CDR.
- integration: Autoridade de execução original, limites de consumo e NO_MUTATION.
- validation: JSONs e consumidores da versão fixada; QA físico não testado.

## affix-potato-cannon-mob-effect-blighted.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Wither vanilla, intervalo e dano periódico nativo.
- parameters: Duração, amplificador, cooldown, stacking e fórmulas exatas.
- targeting: Dispatcher de impacto, receptor vivo, categoria e snapshot.
- costs: Sem mana/charges próprias; cooldown por receptor com CDR.
- integration: Autoridade de execução original, limites de consumo e NO_MUTATION.
- validation: JSONs e consumidores da versão fixada; QA físico não testado.

## affix-potato-cannon-mob-effect-deathbound.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Wither vanilla, stacking e exclusão literal de ID.
- parameters: Duração, amplificador, cooldown, stacking e fórmulas exatas.
- targeting: Dispatcher de impacto, receptor vivo, categoria e snapshot.
- costs: Sem mana/charges próprias; cooldown por receptor com CDR.
- integration: Autoridade de execução original, limites de consumo e NO_MUTATION.
- validation: JSONs e consumidores da versão fixada; QA físico não testado.

## affix-potato-cannon-mob-effect-ensnaring.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Slowness vanilla, composição do modificador de velocidade.
- parameters: Duração, amplificador, cooldown, stacking e fórmulas exatas.
- targeting: Dispatcher de impacto, receptor vivo, categoria e snapshot.
- costs: Sem mana/charges próprias; cooldown por receptor com CDR.
- integration: Autoridade de execução original, limites de consumo e NO_MUTATION.
- validation: JSONs e consumidores da versão fixada; QA físico não testado.

## affix-potato-cannon-mob-effect-fleeting.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Speed vanilla aplicado ao owner vivo atual.
- parameters: Duração, amplificador, cooldown, stacking e fórmulas exatas.
- targeting: Dispatcher de impacto, receptor vivo, categoria e snapshot.
- costs: Sem mana/charges próprias; cooldown por receptor com CDR.
- integration: Autoridade de execução original, limites de consumo e NO_MUTATION.
- validation: JSONs e consumidores da versão fixada; QA físico não testado.

## affix-potato-cannon-mob-effect-grievous.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Grievous AA, modificador healing_received e evento de cura.
- parameters: Duração, amplificador, cooldown, stacking e fórmulas exatas.
- targeting: Dispatcher de impacto, receptor vivo, categoria e snapshot.
- costs: Sem mana/charges próprias; cooldown por receptor com CDR.
- integration: Autoridade de execução original, limites de consumo e NO_MUTATION.
- validation: JSONs e consumidores da versão fixada; QA físico não testado.

## affix-potato-cannon-mob-effect-ivy-laced.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Poison vanilla, intervalo, gate de HP e dano periódico.
- parameters: Duração, amplificador, cooldown, stacking e fórmulas exatas.
- targeting: Dispatcher de impacto, receptor vivo, categoria e snapshot.
- costs: Sem mana/charges próprias; cooldown por receptor com CDR.
- integration: Autoridade de execução original, limites de consumo e NO_MUTATION.
- validation: JSONs e consumidores da versão fixada; QA físico não testado.

## affix-potato-cannon-mob-effect-shulkers.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Levitation vanilla, cálculo vertical e ramos nativos.
- parameters: Duração, amplificador, cooldown, stacking e fórmulas exatas.
- targeting: Dispatcher de impacto, receptor vivo, categoria e snapshot.
- costs: Sem mana/charges próprias; cooldown por receptor com CDR.
- integration: Autoridade de execução original, limites de consumo e NO_MUTATION.
- validation: JSONs e consumidores da versão fixada; QA físico não testado.

## affix-ranged-mob-effect-mana-regen.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Ars Mana Regen e consumidor de mana no alvo do impacto.
- parameters: Duração, amplificador, cooldown, stacking e fórmulas exatas.
- targeting: Dispatcher de impacto, receptor vivo, categoria e snapshot.
- costs: Sem mana/charges próprias; cooldown por receptor com CDR.
- integration: Autoridade de execução original, limites de consumo e NO_MUTATION.
- validation: JSONs e consumidores da versão fixada; QA físico não testado.

## affix-scythe-attribute-berserking.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Overheal direto físico e teto de absorção; Rebound excluído pelo directEntity.
- parameters: Magnitudes, raridade, operação, StepFunction, pesos e gates.
- targeting: Categoria scythe, MAINHAND, portador e consumidor efetivo.
- costs: Atributo passivo, sem mana ou charges próprias; uso nativo.
- integration: Autoridade Malum/Apotheosis/AA, limites e NO_MUTATION.
- validation: JSONs, Malum 1.8.2 e consumidores fixados; QA físico não testado.

## affix-scythe-attribute-forceful.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Attack knockback, evento nativo e sweep Malum de força fixa.
- parameters: Magnitudes, raridade, operação, StepFunction, pesos e gates.
- targeting: Categoria scythe, MAINHAND, portador e consumidor efetivo.
- costs: Atributo passivo, sem mana ou charges próprias; uso nativo.
- integration: Autoridade Malum/Apotheosis/AA, limites e NO_MUTATION.
- validation: JSONs, Malum 1.8.2 e consumidores fixados; QA físico não testado.

## affix-scythe-attribute-giant-slaying.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Current HP dano auxiliar físico, gate e trackers por tipo.
- parameters: Magnitudes, raridade, operação, StepFunction, pesos e gates.
- targeting: Categoria scythe, MAINHAND, portador e consumidor efetivo.
- costs: Atributo passivo, sem mana ou charges próprias; uso nativo.
- integration: Autoridade Malum/Apotheosis/AA, limites e NO_MUTATION.
- validation: JSONs, Malum 1.8.2 e consumidores fixados; QA físico não testado.

## affix-scythe-attribute-glacial.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Cold damage auxiliar, Slowness e limites de directEntity.
- parameters: Magnitudes, raridade, operação, StepFunction, pesos e gates.
- targeting: Categoria scythe, MAINHAND, portador e consumidor efetivo.
- costs: Atributo passivo, sem mana ou charges próprias; uso nativo.
- integration: Autoridade Malum/Apotheosis/AA, limites e NO_MUTATION.
- validation: JSONs, Malum 1.8.2 e consumidores fixados; QA físico não testado.

## affix-scythe-attribute-graceful.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Attack speed e fórmula de carga, sem alterar Rebound por inferência.
- parameters: Magnitudes, raridade, operação, StepFunction, pesos e gates.
- targeting: Categoria scythe, MAINHAND, portador e consumidor efetivo.
- costs: Atributo passivo, sem mana ou charges próprias; uso nativo.
- integration: Autoridade Malum/Apotheosis/AA, limites e NO_MUTATION.
- validation: JSONs, Malum 1.8.2 e consumidores fixados; QA físico não testado.

## affix-scythe-attribute-infernal.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Fire damage auxiliar e duração de fogo após hurt aceito.
- parameters: Magnitudes, raridade, operação, StepFunction, pesos e gates.
- targeting: Categoria scythe, MAINHAND, portador e consumidor efetivo.
- costs: Atributo passivo, sem mana ou charges próprias; uso nativo.
- integration: Autoridade Malum/Apotheosis/AA, limites e NO_MUTATION.
- validation: JSONs, Malum 1.8.2 e consumidores fixados; QA físico não testado.

## affix-scythe-attribute-intricate.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Crit chance, overcrit e source owner atual.
- parameters: Magnitudes, raridade, operação, StepFunction, pesos e gates.
- targeting: Categoria scythe, MAINHAND, portador e consumidor efetivo.
- costs: Atributo passivo, sem mana ou charges próprias; uso nativo.
- integration: Autoridade Malum/Apotheosis/AA, limites e NO_MUTATION.
- validation: JSONs, Malum 1.8.2 e consumidores fixados; QA físico não testado.

## affix-scythe-attribute-lacerating.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Crit damage vanilla e overcrit AA, não dano plano.
- parameters: Magnitudes, raridade, operação, StepFunction, pesos e gates.
- targeting: Categoria scythe, MAINHAND, portador e consumidor efetivo.
- costs: Atributo passivo, sem mana ou charges próprias; uso nativo.
- integration: Autoridade Malum/Apotheosis/AA, limites e NO_MUTATION.
- validation: JSONs, Malum 1.8.2 e consumidores fixados; QA físico não testado.

## affix-scythe-attribute-lengthy.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Entity interaction range, gate servidor e limites de alcance.
- parameters: Magnitudes, raridade, operação, StepFunction, pesos e gates.
- targeting: Categoria scythe, MAINHAND, portador e consumidor efetivo.
- costs: Atributo passivo, sem mana ou charges próprias; uso nativo.
- integration: Autoridade Malum/Apotheosis/AA, limites e NO_MUTATION.
- validation: JSONs, Malum 1.8.2 e consumidores fixados; QA físico não testado.

## affix-scythe-attribute-murderous.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Attack damage composto ADD_MULTIPLIED_BASE e snapshot Rebound.
- parameters: Magnitudes, raridade, operação, StepFunction, pesos e gates.
- targeting: Categoria scythe, MAINHAND, portador e consumidor efetivo.
- costs: Atributo passivo, sem mana ou charges próprias; uso nativo.
- integration: Autoridade Malum/Apotheosis/AA, limites e NO_MUTATION.
- validation: JSONs, Malum 1.8.2 e consumidores fixados; QA físico não testado.

## affix-scythe-attribute-piercing.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Penetração de armadura e atributos efetivos da entidade causadora.
- parameters: Magnitudes, raridade, operação, StepFunction, pesos e gates.
- targeting: Categoria scythe, MAINHAND, portador e consumidor efetivo.
- costs: Atributo passivo, sem mana ou charges próprias; uso nativo.
- integration: Autoridade Malum/Apotheosis/AA, limites e NO_MUTATION.
- validation: JSONs, Malum 1.8.2 e consumidores fixados; QA físico não testado.

## affix-scythe-attribute-vampiric.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Life steal direto físico, heal e CDR não aplicável.
- parameters: Magnitudes, raridade, operação, StepFunction, pesos e gates.
- targeting: Categoria scythe, MAINHAND, portador e consumidor efetivo.
- costs: Atributo passivo, sem mana ou charges próprias; uso nativo.
- integration: Autoridade Malum/Apotheosis/AA, limites e NO_MUTATION.
- validation: JSONs, Malum 1.8.2 e consumidores fixados; QA físico não testado.

## affix-scythe-attribute-vandalous.md

- identity: JSON regular/Ancient, registro Lodestone e versões pinados.
- behavior: AttributeAffix, atributo efetivo e consumidor Lodestone/Malum delimitados.
- parameters: Magnitudes, operação, raridades, gates, faixa, fórmula e composição.
- targeting: Categoria/slot, portador, causing/alvo e filtros de dano.
- costs: Sem cast, mana ou cooldown próprio; custos e estados nativos.
- integration: Autoridade host/Lodestone/Malum, pontos observáveis, NO_MUTATION.
- validation: Blobs pinados; sem paridade binária, launch, QA ou config efetiva.

## affix-scythe-attribute-violent.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Attack damage ADD_VALUE e fórmula vanilla, snapshot Rebound.
- parameters: Magnitudes, raridade, operação, StepFunction, pesos e gates.
- targeting: Categoria scythe, MAINHAND, portador e consumidor efetivo.
- costs: Atributo passivo, sem mana ou charges próprias; uso nativo.
- integration: Autoridade Malum/Apotheosis/AA, limites e NO_MUTATION.
- validation: JSONs, Malum 1.8.2 e consumidores fixados; QA físico não testado.

## affix-scythe-executing.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Limiar HP/maxHP por raridade, força local e proteção por totem; die sem hurt.
- parameters: Raridades, magnitudes ou duração/amplificador/CD/rolls exatos e StepFunction.
- targeting: LivingEntity vivo no servidor, atacante e limiar estrito.
- costs: Sem mana/cast/charges próprias; CD do perfil e custos nativos delimitados.
- integration: Autoridade Malum/Apotheosis/AA, estado e NO_MUTATION.
- validation: JSONs, consumidores 8.8.0/AA2.10.1 e Malum 1.8.2 pinados; sem QA.

## affix-scythe-festive.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Chance/rolls por raridade, exclusão de equipamento marcado, copia drops originais.
- parameters: Raridades, magnitudes ou duração/amplificador/CD/rolls exatos e StepFunction.
- targeting: LivingDropsEvent com Player causador, vítima não Player e mainhand atual.
- costs: Sem mana/cast/charges próprias; CD do perfil e custos nativos delimitados.
- integration: Autoridade Malum/Apotheosis/AA, estado e NO_MUTATION.
- validation: JSONs, consumidores 8.8.0/AA2.10.1 e Malum 1.8.2 pinados; sem QA.

## affix-scythe-mob-effect-bloodletting.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Bleeding, tick periódico e dano 1+A; autoria lastAttacker do alvo.
- parameters: Raridades, magnitudes ou duração/amplificador/CD/rolls exatos e StepFunction.
- targeting: Pós-ataque em alvo LivingEntity, receptor vítima.
- costs: Sem mana/cast/charges próprias; CD do perfil e custos nativos delimitados.
- integration: Autoridade Malum/Apotheosis/AA, estado e NO_MUTATION.
- validation: JSONs, consumidores 8.8.0/AA2.10.1 e Malum 1.8.2 pinados; sem QA.

## affix-scythe-mob-effect-caustic.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Sundering, fórmula de resistência e dano após armadura, clamp nativo.
- parameters: Raridades, magnitudes ou duração/amplificador/CD/rolls exatos e StepFunction.
- targeting: Pós-ataque em alvo LivingEntity, receptor vítima.
- costs: Sem mana/cast/charges próprias; CD do perfil e custos nativos delimitados.
- integration: Autoridade Malum/Apotheosis/AA, estado e NO_MUTATION.
- validation: JSONs, consumidores 8.8.0/AA2.10.1 e Malum 1.8.2 pinados; sem QA.

## affix-scythe-mob-effect-elusive.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Speed, MOVEMENT_SPEED, multiplicador .2*(A+1), composição nativa.
- parameters: Raridades, magnitudes ou duração/amplificador/CD/rolls exatos e StepFunction.
- targeting: Pós-ataque, receptor usuário vivo.
- costs: Sem mana/cast/charges próprias; CD do perfil e custos nativos delimitados.
- integration: Autoridade Malum/Apotheosis/AA, estado e NO_MUTATION.
- validation: JSONs, consumidores 8.8.0/AA2.10.1 e Malum 1.8.2 pinados; sem QA.

## affix-scythe-mob-effect-omniscient.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Knowledge, XP efetivo K*(A+1), consumidores de drops e configuração.
- parameters: Raridades, magnitudes ou duração/amplificador/CD/rolls exatos e StepFunction.
- targeting: Pós-ataque, receptor usuário vivo.
- costs: Sem mana/cast/charges próprias; CD do perfil e custos nativos delimitados.
- integration: Autoridade Malum/Apotheosis/AA, estado e NO_MUTATION.
- validation: JSONs, consumidores 8.8.0/AA2.10.1 e Malum 1.8.2 pinados; sem QA.

## affix-scythe-mob-effect-sophisticated.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Knowledge, XP efetivo K*(A+1), consumidores de drops e configuração.
- parameters: Raridades, magnitudes ou duração/amplificador/CD/rolls exatos e StepFunction.
- targeting: Pós-ataque, receptor usuário vivo.
- costs: Sem mana/cast/charges próprias; CD do perfil e custos nativos delimitados.
- integration: Autoridade Malum/Apotheosis/AA, estado e NO_MUTATION.
- validation: JSONs, consumidores 8.8.0/AA2.10.1 e Malum 1.8.2 pinados; sem QA.

## affix-scythe-mob-effect-weakening.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Weakness, ATTACK_DAMAGE -4*(A+1), composição e clamp.
- parameters: Raridades, magnitudes ou duração/amplificador/CD/rolls exatos e StepFunction.
- targeting: Pós-ataque em alvo LivingEntity, receptor vítima.
- costs: Sem mana/cast/charges próprias; CD do perfil e custos nativos delimitados.
- integration: Autoridade Malum/Apotheosis/AA, estado e NO_MUTATION.
- validation: JSONs, consumidores 8.8.0/AA2.10.1 e Malum 1.8.2 pinados; sem QA.

## affix-staff-executing.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Força local, limiar HP/maxHP, totem, autoria e die sem hurt.
- parameters: Raridades, magnitudes/duração/amplificador/CD/rolls e StepFunction.
- targeting: Servidor, alvo LivingEntity vivo, gate estrito e dispatcher.
- costs: Sem mana/cast/charges próprias; CD do perfil e custos Staff nativos.
- integration: Autoridade Malum/Apotheosis/AA, estado, snapshot e NO_MUTATION.
- validation: JSONs, Malum1.8.2 e consumidores 8.8.0/AA2.10.1 pinados; sem QA.

## affix-staff-festive.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Chance e rolls; exclusão de drops marcados e cópias, mainhand atual.
- parameters: Raridades, magnitudes/duração/amplificador/CD/rolls e StepFunction.
- targeting: LivingDropsEvent, vítima não Player e causing Player.
- costs: Sem mana/cast/charges próprias; CD do perfil e custos Staff nativos.
- integration: Autoridade Malum/Apotheosis/AA, estado, snapshot e NO_MUTATION.
- validation: JSONs, Malum1.8.2 e consumidores 8.8.0/AA2.10.1 pinados; sem QA.

## affix-staff-melee-attribute-berserking.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Overheal direto físico, q de dano final, teto absorção; bolt não passa directEntity.
- parameters: Raridades, magnitudes/duração/amplificador/CD/rolls e StepFunction.
- targeting: Portador staff MAINHAND; fonte direta física.
- costs: Sem mana/cast/charges próprias; CD do perfil e custos Staff nativos.
- integration: Autoridade Malum/Apotheosis/AA, estado, snapshot e NO_MUTATION.
- validation: JSONs, Malum1.8.2 e consumidores 8.8.0/AA2.10.1 pinados; sem QA.

## affix-staff-melee-attribute-forceful.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: ATTACK_KNOCKBACK, consulta atributo, sprint, k/2 e resistência.
- parameters: Raridades, magnitudes/duração/amplificador/CD/rolls e StepFunction.
- targeting: Portador MAINHAND, ataque Player aceito; não bolt.
- costs: Sem mana/cast/charges próprias; CD do perfil e custos Staff nativos.
- integration: Autoridade Malum/Apotheosis/AA, estado, snapshot e NO_MUTATION.
- validation: JSONs, Malum1.8.2 e consumidores 8.8.0/AA2.10.1 pinados; sem QA.

## affix-staff-melee-attribute-giant-slaying.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Current HP damage direto físico, fórmula, força e recursão; bolt excluído.
- parameters: Raridades, magnitudes/duração/amplificador/CD/rolls e StepFunction.
- targeting: Portador e alvo vivo, fonte direta física.
- costs: Sem mana/cast/charges próprias; CD do perfil e custos Staff nativos.
- integration: Autoridade Malum/Apotheosis/AA, estado, snapshot e NO_MUTATION.
- validation: JSONs, Malum1.8.2 e consumidores 8.8.0/AA2.10.1 pinados; sem QA.

## affix-staff-melee-attribute-graceful.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Attack speed e recarga vanilla, h, dano; carga Staff usa atributo distinto.
- parameters: Raridades, magnitudes/duração/amplificador/CD/rolls e StepFunction.
- targeting: Portador MAINHAND, ataque vanilla.
- costs: Sem mana/cast/charges próprias; CD do perfil e custos Staff nativos.
- integration: Autoridade Malum/Apotheosis/AA, estado, snapshot e NO_MUTATION.
- validation: JSONs, Malum1.8.2 e consumidores 8.8.0/AA2.10.1 pinados; sem QA.

## affix-staff-melee-attribute-intricate.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Crit chance, loop de crítico AA, atributos do causing owner vivos.
- parameters: Raridades, magnitudes/duração/amplificador/CD/rolls e StepFunction.
- targeting: Source causing LivingEntity; tags e gate de crítico.
- costs: Sem mana/cast/charges próprias; CD do perfil e custos Staff nativos.
- integration: Autoridade Malum/Apotheosis/AA, estado, snapshot e NO_MUTATION.
- validation: JSONs, Malum1.8.2 e consumidores 8.8.0/AA2.10.1 pinados; sem QA.

## affix-staff-melee-attribute-lacerating.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Crit damage, loop AA e CriticalHitEvent vanilla separados.
- parameters: Raridades, magnitudes/duração/amplificador/CD/rolls e StepFunction.
- targeting: Source causing LivingEntity ou crítico vanilla elegível.
- costs: Sem mana/cast/charges próprias; CD do perfil e custos Staff nativos.
- integration: Autoridade Malum/Apotheosis/AA, estado, snapshot e NO_MUTATION.
- validation: JSONs, Malum1.8.2 e consumidores 8.8.0/AA2.10.1 pinados; sem QA.

## affix-staff-melee-attribute-magekilling.md

- identity: JSON regular/Ancient, registro Lodestone e versões pinados.
- behavior: AttributeAffix, atributo efetivo e consumidor Lodestone/Malum delimitados.
- parameters: Magnitudes, operação, raridades, gates, faixa, fórmula e composição.
- targeting: Categoria/slot, portador, causing/alvo e filtros de dano.
- costs: Sem cast, mana ou cooldown próprio; custos e estados nativos.
- integration: Autoridade host/Lodestone/Malum, pontos observáveis, NO_MUTATION.
- validation: Blobs pinados; sem paridade binária, launch, QA ou config efetiva.

## affix-staff-melee-attribute-murderous.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Attack damage ADD_MULTIPLIED_BASE, recarga e composição, não MAGIC_DAMAGE.
- parameters: Raridades, magnitudes/duração/amplificador/CD/rolls e StepFunction.
- targeting: Portador MAINHAND, Player.attack.
- costs: Sem mana/cast/charges próprias; CD do perfil e custos Staff nativos.
- integration: Autoridade Malum/Apotheosis/AA, estado, snapshot e NO_MUTATION.
- validation: JSONs, Malum1.8.2 e consumidores 8.8.0/AA2.10.1 pinados; sem QA.

## affix-staff-melee-attribute-mystic.md

- identity: JSON regular/Ancient, registro Lodestone e versões pinados.
- behavior: AttributeAffix, atributo efetivo e consumidor Lodestone/Malum delimitados.
- parameters: Magnitudes, operação, raridades, gates, faixa, fórmula e composição.
- targeting: Categoria/slot, portador, causing/alvo e filtros de dano.
- costs: Sem cast, mana ou cooldown próprio; custos e estados nativos.
- integration: Autoridade host/Lodestone/Malum, pontos observáveis, NO_MUTATION.
- validation: Blobs pinados; sem paridade binária, launch, QA ou config efetiva.

## affix-staff-melee-attribute-piercing.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Armor pierce e mitigação AA, toughness e armadura negativa.
- parameters: Raridades, magnitudes/duração/amplificador/CD/rolls e StepFunction.
- targeting: Causing LivingEntity, rota armor não bypass.
- costs: Sem mana/cast/charges próprias; CD do perfil e custos Staff nativos.
- integration: Autoridade Malum/Apotheosis/AA, estado, snapshot e NO_MUTATION.
- validation: JSONs, Malum1.8.2 e consumidores 8.8.0/AA2.10.1 pinados; sem QA.

## affix-staff-melee-attribute-vampiric.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Life steal direto físico, q de dano e heal, bolt excluído.
- parameters: Raridades, magnitudes/duração/amplificador/CD/rolls e StepFunction.
- targeting: Portador e alvo, source direct LivingEntity.
- costs: Sem mana/cast/charges próprias; CD do perfil e custos Staff nativos.
- integration: Autoridade Malum/Apotheosis/AA, estado, snapshot e NO_MUTATION.
- validation: JSONs, Malum1.8.2 e consumidores 8.8.0/AA2.10.1 pinados; sem QA.

## affix-staff-melee-attribute-vandalous.md

- identity: JSON regular/Ancient, registro Lodestone e versões pinados.
- behavior: AttributeAffix, atributo efetivo e consumidor Lodestone/Malum delimitados.
- parameters: Magnitudes, operação, raridades, gates, faixa, fórmula e composição.
- targeting: Categoria/slot, portador, causing/alvo e filtros de dano.
- costs: Sem cast, mana ou cooldown próprio; custos e estados nativos.
- integration: Autoridade host/Lodestone/Malum, pontos observáveis, NO_MUTATION.
- validation: Blobs pinados; sem paridade binária, launch, QA ou config efetiva.

## affix-staff-melee-attribute-violent.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Attack damage ADD_VALUE, composição e recarga vanilla.
- parameters: Raridades, magnitudes/duração/amplificador/CD/rolls e StepFunction.
- targeting: Portador MAINHAND, Player.attack.
- costs: Sem mana/cast/charges próprias; CD do perfil e custos Staff nativos.
- integration: Autoridade Malum/Apotheosis/AA, estado, snapshot e NO_MUTATION.
- validation: JSONs, Malum1.8.2 e consumidores 8.8.0/AA2.10.1 pinados; sem QA.

## affix-staff-melee-attribute-wizarding.md

- identity: JSON regular/Ancient, registro Lodestone e versões pinados.
- behavior: AttributeAffix, atributo efetivo e consumidor Lodestone/Malum delimitados.
- parameters: Magnitudes, operação, raridades, gates, faixa, fórmula e composição.
- targeting: Categoria/slot, portador, causing/alvo e filtros de dano.
- costs: Sem cast, mana ou cooldown próprio; custos e estados nativos.
- integration: Autoridade host/Lodestone/Malum, pontos observáveis, NO_MUTATION.
- validation: Blobs pinados; sem paridade binária, launch, QA ou config efetiva.

## affix-staff-melee-mob-effect-bloodletting.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Bleeding periodicidade e 1+A HP, autoria lastAttacker.
- parameters: Raridades, magnitudes/duração/amplificador/CD/rolls e StepFunction.
- targeting: PostAttack, vítima LivingEntity.
- costs: Sem mana/cast/charges próprias; CD do perfil e custos Staff nativos.
- integration: Autoridade Malum/Apotheosis/AA, estado, snapshot e NO_MUTATION.
- validation: JSONs, Malum1.8.2 e consumidores 8.8.0/AA2.10.1 pinados; sem QA.

## affix-staff-melee-mob-effect-caustic.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Sundering no magic absorb, resistência e clamp.
- parameters: Raridades, magnitudes/duração/amplificador/CD/rolls e StepFunction.
- targeting: PostAttack, vítima LivingEntity.
- costs: Sem mana/cast/charges próprias; CD do perfil e custos Staff nativos.
- integration: Autoridade Malum/Apotheosis/AA, estado, snapshot e NO_MUTATION.
- validation: JSONs, Malum1.8.2 e consumidores 8.8.0/AA2.10.1 pinados; sem QA.

## affix-staff-melee-mob-effect-elusive.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Speed multiplicador .2*(A+1), movimento nativo.
- parameters: Raridades, magnitudes/duração/amplificador/CD/rolls e StepFunction.
- targeting: PostAttack, usuário vivo.
- costs: Sem mana/cast/charges próprias; CD do perfil e custos Staff nativos.
- integration: Autoridade Malum/Apotheosis/AA, estado, snapshot e NO_MUTATION.
- validation: JSONs, Malum1.8.2 e consumidores 8.8.0/AA2.10.1 pinados; sem QA.

## affix-staff-melee-mob-effect-omniscient.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Knowledge XP, K configurável e consumidores de drops.
- parameters: Raridades, magnitudes/duração/amplificador/CD/rolls e StepFunction.
- targeting: PostAttack, usuário vivo.
- costs: Sem mana/cast/charges próprias; CD do perfil e custos Staff nativos.
- integration: Autoridade Malum/Apotheosis/AA, estado, snapshot e NO_MUTATION.
- validation: JSONs, Malum1.8.2 e consumidores 8.8.0/AA2.10.1 pinados; sem QA.

## affix-staff-melee-mob-effect-sophisticated.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Knowledge XP, K configurável e consumidores de drops.
- parameters: Raridades, magnitudes/duração/amplificador/CD/rolls e StepFunction.
- targeting: PostAttack, usuário vivo.
- costs: Sem mana/cast/charges próprias; CD do perfil e custos Staff nativos.
- integration: Autoridade Malum/Apotheosis/AA, estado, snapshot e NO_MUTATION.
- validation: JSONs, Malum1.8.2 e consumidores 8.8.0/AA2.10.1 pinados; sem QA.

## affix-staff-melee-mob-effect-weakening.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Weakness −4*(A+1) no ATTACK_DAMAGE.
- parameters: Raridades, magnitudes/duração/amplificador/CD/rolls e StepFunction.
- targeting: PostAttack, vítima LivingEntity.
- costs: Sem mana/cast/charges próprias; CD do perfil e custos Staff nativos.
- integration: Autoridade Malum/Apotheosis/AA, estado, snapshot e NO_MUTATION.
- validation: JSONs, Malum1.8.2 e consumidores 8.8.0/AA2.10.1 pinados; sem QA.

## affix-staff-ranged-attribute-agile.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Charge duration T=20*C, gates uso/charge/release.
- parameters: Raridades, magnitudes/duração/amplificador/CD/rolls e StepFunction.
- targeting: Portador MAINHAND, staff e entidade usando.
- costs: Sem mana/cast/charges próprias; CD do perfil e custos Staff nativos.
- integration: Autoridade Malum/Apotheosis/AA, estado, snapshot e NO_MUTATION.
- validation: JSONs, Malum1.8.2 e consumidores 8.8.0/AA2.10.1 pinados; sem QA.

## affix-staff-ranged-attribute-ample.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Charge capacity, dívida e recuperação de segmentos, consumeAll.
- parameters: Raridades, magnitudes/duração/amplificador/CD/rolls e StepFunction.
- targeting: Portador MAINHAND; attachment de entidade.
- costs: Sem mana/cast/charges próprias; CD do perfil e custos Staff nativos.
- integration: Autoridade Malum/Apotheosis/AA, estado, snapshot e NO_MUTATION.
- validation: JSONs, Malum1.8.2 e consumidores 8.8.0/AA2.10.1 pinados; sem QA.

## affix-staff-ranged-attribute-capacious.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Charge capacity multiplicativa, limite, dívida e recuperação.
- parameters: Raridades, magnitudes/duração/amplificador/CD/rolls e StepFunction.
- targeting: Portador MAINHAND; attachment de entidade.
- costs: Sem mana/cast/charges próprias; CD do perfil e custos Staff nativos.
- integration: Autoridade Malum/Apotheosis/AA, estado, snapshot e NO_MUTATION.
- validation: JSONs, Malum1.8.2 e consumidores 8.8.0/AA2.10.1 pinados; sem QA.

## affix-staff-ranged-attribute-windswept.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Movement speed multiplicativo e consumidor movimento, não bolt.
- parameters: Raridades, magnitudes/duração/amplificador/CD/rolls e StepFunction.
- targeting: Portador MAINHAND, movimento nativo.
- costs: Sem mana/cast/charges próprias; CD do perfil e custos Staff nativos.
- integration: Autoridade Malum/Apotheosis/AA, estado, snapshot e NO_MUTATION.
- validation: JSONs, Malum1.8.2 e consumidores 8.8.0/AA2.10.1 pinados; sem QA.

## affix-staff-ranged-enchantment-prosperous.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Looting SINGLE e consulta gameplay, níveis e loot do owner atual.
- parameters: Raridades, magnitudes/duração/amplificador/CD/rolls e StepFunction.
- targeting: Mainhand do atacante LivingEntity e tabela elegível.
- costs: Sem mana/cast/charges próprias; CD do perfil e custos Staff nativos.
- integration: Autoridade Malum/Apotheosis/AA, estado, snapshot e NO_MUTATION.
- validation: JSONs, Malum1.8.2 e consumidores 8.8.0/AA2.10.1 pinados; sem QA.

## affix-staff-ranged-mob-effect-acidic.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Sundering no magic absorb, resistência e clamp.
- parameters: Raridades, magnitudes/duração/amplificador/CD/rolls e StepFunction.
- targeting: ProjectileImpact ENTITY, snapshot, vítima LivingEntity.
- costs: Sem mana/cast/charges próprias; CD do perfil e custos Staff nativos.
- integration: Autoridade Malum/Apotheosis/AA, estado, snapshot e NO_MUTATION.
- validation: JSONs, Malum1.8.2 e consumidores 8.8.0/AA2.10.1 pinados; sem QA.

## affix-staff-ranged-mob-effect-ensnaring.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Slowness multiplicador −.15*(A+1), movimento nativo.
- parameters: Raridades, magnitudes/duração/amplificador/CD/rolls e StepFunction.
- targeting: ProjectileImpact ENTITY, snapshot, vítima LivingEntity.
- costs: Sem mana/cast/charges próprias; CD do perfil e custos Staff nativos.
- integration: Autoridade Malum/Apotheosis/AA, estado, snapshot e NO_MUTATION.
- validation: JSONs, Malum1.8.2 e consumidores 8.8.0/AA2.10.1 pinados; sem QA.

## affix-staff-ranged-mob-effect-fleeting.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Speed multiplicador .2*(A+1), movimento nativo.
- parameters: Raridades, magnitudes/duração/amplificador/CD/rolls e StepFunction.
- targeting: ProjectileImpact ENTITY, snapshot, owner LivingEntity.
- costs: Sem mana/cast/charges próprias; CD do perfil e custos Staff nativos.
- integration: Autoridade Malum/Apotheosis/AA, estado, snapshot e NO_MUTATION.
- validation: JSONs, Malum1.8.2 e consumidores 8.8.0/AA2.10.1 pinados; sem QA.

## affix-staff-ranged-mob-effect-grievous.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Grievous −.4*(A+1) healing received e evento heal.
- parameters: Raridades, magnitudes/duração/amplificador/CD/rolls e StepFunction.
- targeting: ProjectileImpact ENTITY, snapshot, vítima LivingEntity.
- costs: Sem mana/cast/charges próprias; CD do perfil e custos Staff nativos.
- integration: Autoridade Malum/Apotheosis/AA, estado, snapshot e NO_MUTATION.
- validation: JSONs, Malum1.8.2 e consumidores 8.8.0/AA2.10.1 pinados; sem QA.

## affix-staff-ranged-mob-effect-ivy-laced.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Poison período 25>>A, HP>1 e pedido 1 HP.
- parameters: Raridades, magnitudes/duração/amplificador/CD/rolls e StepFunction.
- targeting: ProjectileImpact ENTITY, snapshot, vítima LivingEntity.
- costs: Sem mana/cast/charges próprias; CD do perfil e custos Staff nativos.
- integration: Autoridade Malum/Apotheosis/AA, estado, snapshot e NO_MUTATION.
- validation: JSONs, Malum1.8.2 e consumidores 8.8.0/AA2.10.1 pinados; sem QA.

## affix-staff-ranged-mob-effect-shulkers.md

- identity: IDs regular/ancient, release, condições e source pinados.
- behavior: Levitation, fórmula vy e ramos movimento vanilla.
- parameters: Raridades, magnitudes/duração/amplificador/CD/rolls e StepFunction.
- targeting: ProjectileImpact ENTITY, snapshot, vítima LivingEntity.
- costs: Sem mana/cast/charges próprias; CD do perfil e custos Staff nativos.
- integration: Autoridade Malum/Apotheosis/AA, estado, snapshot e NO_MUTATION.
- validation: JSONs, Malum1.8.2 e consumidores 8.8.0/AA2.10.1 pinados; sem QA.

## candle-holder-arcana.md

- identity: Source pinado do addon, alvo e propriedades no JAR publisher Supplementaries 4.1.4 e metadata verificados.
- behavior: Leitura CANDLES e contribuição de Arcana, lookup e precedência do registry, agregação e consumidor de encantamento.
- parameters: Inteiro 1..4, padrão e incremento cap4, Arcana bruta 1,25..5, clamp/limiares da mesa.
- targeting: Classe CandleHolderBlock, BlockState e posição elegível na varredura da mesa; nenhuma seleção de entidade.
- costs: Getter puro; custo do bloco/encantamento nativo, sem mana ou cooldown próprio.
- integration: EnchantmentStatBlock e EnchantingStatRegistry; autoridade do host, sem hook mutador.
- validation: JAR alvo publisher SHA-256, artefato ZIP verificado, offsets JVM e fonte host pinada; sem launch.

## curio-adorned-boots.md

- identity: ID, versão, gate, SHA-1.
- behavior: Equip e defaults nativos.
- parameters: Stack, slot, peso e quality.
- targeting: Tag, slot ativo e validação.
- costs: Sem mana/CD; move stack.
- integration: Ownership e NO_MUTATION.
- validation: JSON/source pinados; sem QA.

## curio-back-plate.md

- identity: ID, versão, gate, SHA-1.
- behavior: Equip e defaults nativos.
- parameters: Stack, slot, peso e quality.
- targeting: Tag, slot ativo e validação.
- costs: Sem mana/CD; move stack.
- integration: Ownership e NO_MUTATION.
- validation: JSON/source pinados; sem QA.

## curio-body-chain.md

- identity: ID, versão, gate, SHA-1.
- behavior: Equip e defaults nativos.
- parameters: Stack, slot, peso e quality.
- targeting: Tag, slot ativo e validação.
- costs: Sem mana/CD; move stack.
- integration: Ownership e NO_MUTATION.
- validation: JSON/source pinados; sem QA.

## curio-embellished-curio.md

- identity: ID, versão, gate, SHA-1.
- behavior: Equip e defaults nativos.
- parameters: Stack, slot, peso e quality.
- targeting: Tag, slot ativo e validação.
- costs: Sem mana/CD; move stack.
- integration: Ownership e NO_MUTATION.
- validation: JSON/source pinados; sem QA.

## curio-fancy-charm.md

- identity: ID, versão, gate, SHA-1.
- behavior: Equip e defaults nativos.
- parameters: Stack, slot, peso e quality.
- targeting: Tag, slot ativo e validação.
- costs: Sem mana/CD; move stack.
- integration: Ownership e NO_MUTATION.
- validation: JSON/source pinados; sem QA.

## curio-flashy-bracelet.md

- identity: ID, versão, gate, SHA-1.
- behavior: Equip e defaults nativos.
- parameters: Stack, slot, peso e quality.
- targeting: Tag, slot ativo e validação.
- costs: Sem mana/CD; move stack.
- integration: Ownership e NO_MUTATION.
- validation: JSON/source pinados; sem QA.

## curio-florid-belt.md

- identity: ID, versão, gate, SHA-1.
- behavior: Equip e defaults nativos.
- parameters: Stack, slot, peso e quality.
- targeting: Tag, slot ativo e validação.
- costs: Sem mana/CD; move stack.
- integration: Ownership e NO_MUTATION.
- validation: JSON/source pinados; sem QA.

## curio-head-cover.md

- identity: ID, versão, gate, SHA-1.
- behavior: Equip e defaults nativos.
- parameters: Stack, slot, peso e quality.
- targeting: Tag, slot ativo e validação.
- costs: Sem mana/CD; move stack.
- integration: Ownership e NO_MUTATION.
- validation: JSON/source pinados; sem QA.

## curio-ornamented-necklace.md

- identity: ID, versão, gate, SHA-1.
- behavior: Equip e defaults nativos.
- parameters: Stack, slot, peso e quality.
- targeting: Tag, slot ativo e validação.
- costs: Sem mana/CD; move stack.
- integration: Ownership e NO_MUTATION.
- validation: JSON/source pinados; sem QA.

## curio-ornate-ring.md

- identity: ID, versão, gate, SHA-1.
- behavior: Equip e defaults nativos.
- parameters: Stack, slot, peso e quality.
- targeting: Tag, slot ativo e validação.
- costs: Sem mana/CD; move stack.
- integration: Ownership e NO_MUTATION.
- validation: JSON/source pinados; sem QA.

## curio-showy-gloves.md

- identity: ID, versão, gate, SHA-1.
- behavior: Equip e defaults nativos.
- parameters: Stack, slot, peso e quality.
- targeting: Tag, slot ativo e validação.
- costs: Sem mana/CD; move stack.
- integration: Ownership e NO_MUTATION.
- validation: JSON/source pinados; sem QA.

## double-skull-quanta.md

- identity: Mixin DoubleSkullBlock e tile alvo Amendments 2.3.5 exata; JAR addon e dados verificados.
- behavior: Comparações de dois skulls, fallback externo, dereference interno nulo e consumidor 1.6.2.
- parameters: Quanta 10/15/20, estados válidos, clamp e precedência host.
- targeting: BlockState/posição e classe tile, sem targeting entidade.
- costs: Getter puro; custo nativo de bloco/mesa.
- integration: EnchantmentStatBlock, estado/NBT herdado, sem hook mutador.
- validation: SHA-256 target/addon, artefato, offsets JVM, source pinado; sem launch.

## extra-gem-apotheosis-core-ballast.md

- identity: JSONs de extensão e alvo stock 8.8.0 pinados, versões e registry.
- behavior: Seleção de gem bonus por categoria, emissão e consumidores finais delimitados.
- parameters: Pureza discreta, operações, faixas e fórmula nativa comprovadas.
- targeting: Categorias e grupos de slot, portador e gates de cada consumidor.
- costs: Socket/pureza e custos nativos, sem cast próprio.
- integration: Autoridade host/vanilla/NeoForge/Malum, NO_MUTATION.
- validation: Blobs fixados e condições; sem paridade JAR, launch, config ou QA.

## extra-gem-apotheosis-core-brawlers.md

- identity: IDs dos recursos extra, gema base 8.8.0, blobs, condições, unique e min_purity pinados.
- behavior: ATTACK_DAMAGE ADD_VALUE; ataque nativo com força/encantamento/mitigação, não magicDamage do bolt.
- parameters: Mapas discretos de pureza e operações originais; composição B/C/clamp e consumidor documentados.
- targeting: Classes extras disjuntas de base e entre si no recorte stock; GemInstance válido, categoria e grupo de slot; alvo nativo.
- costs: Passivo de atributo, sem cast/mana/CD próprios; consumo de gema/estado de socket nativos.
- integration: AdventureEvents → SocketHelper → SocketedGems → GemInstance → codec; adaptação de Curios; NO_MUTATION e configuração condicionada.
- validation: JSONs addon e base, host 8.8.0 e consumidores pinados; source e SHA-1 de release, não equivalência física.

## extra-gem-apotheosis-core-breach.md

- identity: IDs dos recursos extra, gema base 8.8.0, blobs, condições, unique e min_purity pinados.
- behavior: ARMOR_TOUGHNESS Curios e ARMOR_SHRED Malum, fórmulas de bypass/mitigação AA2.10.1.
- parameters: Mapas discretos de pureza e operações originais; composição B/C/clamp e consumidor documentados.
- targeting: Classes extras disjuntas de base e entre si no recorte stock; GemInstance válido, categoria e grupo de slot; alvo nativo.
- costs: Passivo de atributo, sem cast/mana/CD próprios; consumo de gema/estado de socket nativos.
- integration: AdventureEvents → SocketHelper → SocketedGems → GemInstance → codec; adaptação de Curios; NO_MUTATION e configuração condicionada.
- validation: JSONs addon e base, host 8.8.0 e consumidores pinados; source e SHA-1 de release, não equivalência física.

## extra-gem-apotheosis-core-combatant.md

- identity: IDs dos recursos extra, gema base 8.8.0, blobs, condições, unique e min_purity pinados.
- behavior: CRIT_CHANCE Curios, loop crítico AA; PROJECTILE_DAMAGE Malum, direct Projectile + causing LivingEntity.
- parameters: Mapas discretos de pureza e operações originais; composição B/C/clamp e consumidor documentados.
- targeting: Classes extras disjuntas de base e entre si no recorte stock; GemInstance válido, categoria e grupo de slot; alvo nativo.
- costs: Passivo de atributo, sem cast/mana/CD próprios; consumo de gema/estado de socket nativos.
- integration: AdventureEvents → SocketHelper → SocketedGems → GemInstance → codec; adaptação de Curios; NO_MUTATION e configuração condicionada.
- validation: JSONs addon e base, host 8.8.0 e consumidores pinados; source e SHA-1 de release, não equivalência física.

## extra-gem-apotheosis-core-guardian.md

- identity: IDs dos recursos extra, gema base 8.8.0, blobs, condições, unique e min_purity pinados.
- behavior: KNOCKBACK_RESISTANCE, escala de impulso e evento cancelável.
- parameters: Mapas discretos de pureza e operações originais; composição B/C/clamp e consumidor documentados.
- targeting: Classes extras disjuntas de base e entre si no recorte stock; GemInstance válido, categoria e grupo de slot; alvo nativo.
- costs: Passivo de atributo, sem cast/mana/CD próprios; consumo de gema/estado de socket nativos.
- integration: AdventureEvents → SocketHelper → SocketedGems → GemInstance → codec; adaptação de Curios; NO_MUTATION e configuração condicionada.
- validation: JSONs addon e base, host 8.8.0 e consumidores pinados; source e SHA-1 de release, não equivalência física.

## extra-gem-apotheosis-core-lightning.md

- identity: JSONs de extensão e alvo stock 8.8.0 pinados, versões e registry.
- behavior: Seleção de gem bonus por categoria, emissão e consumidores finais delimitados.
- parameters: Pureza discreta, operações, faixas e fórmula nativa comprovadas.
- targeting: Categorias e grupos de slot, portador e gates de cada consumidor.
- costs: Socket/pureza e custos nativos, sem cast próprio.
- integration: Autoridade host/vanilla/NeoForge/Malum, NO_MUTATION.
- validation: Blobs fixados e condições; sem paridade JAR, launch, config ou QA.

## extra-gem-apotheosis-core-lunar.md

- identity: JSONs de extensão e alvo stock 8.8.0 pinados, versões e registry.
- behavior: Seleção de gem bonus por categoria, emissão e consumidores finais delimitados.
- parameters: Pureza discreta, operações, faixas e fórmula nativa comprovadas.
- targeting: Categorias e grupos de slot, portador e gates de cada consumidor.
- costs: Socket/pureza e custos nativos, sem cast próprio.
- integration: Autoridade host/vanilla/NeoForge/Malum, NO_MUTATION.
- validation: Blobs fixados e condições; sem paridade JAR, launch, config ou QA.

## extra-gem-apotheosis-core-samurai.md

- identity: IDs dos recursos extra, gema base 8.8.0, blobs, condições, unique e min_purity pinados.
- behavior: ARMOR_SHRED multiplicativo, base zero e rota de armadura AA.
- parameters: Mapas discretos de pureza e operações originais; composição B/C/clamp e consumidor documentados.
- targeting: Classes extras disjuntas de base e entre si no recorte stock; GemInstance válido, categoria e grupo de slot; alvo nativo.
- costs: Passivo de atributo, sem cast/mana/CD próprios; consumo de gema/estado de socket nativos.
- integration: AdventureEvents → SocketHelper → SocketedGems → GemInstance → codec; adaptação de Curios; NO_MUTATION e configuração condicionada.
- validation: JSONs addon e base, host 8.8.0 e consumidores pinados; source e SHA-1 de release, não equivalência física.

## extra-gem-apotheosis-core-slipstream.md

- identity: IDs dos recursos extra, gema base 8.8.0, blobs, condições, unique e min_purity pinados.
- behavior: MOVEMENT_SPEED Curios, CHARGE_DURATION staff, ATTACK_SPEED scythe; consumidores distintos.
- parameters: Mapas discretos de pureza e operações originais; composição B/C/clamp e consumidor documentados.
- targeting: Classes extras disjuntas de base e entre si no recorte stock; GemInstance válido, categoria e grupo de slot; alvo nativo.
- costs: Passivo de atributo, sem cast/mana/CD próprios; consumo de gema/estado de socket nativos.
- integration: AdventureEvents → SocketHelper → SocketedGems → GemInstance → codec; adaptação de Curios; NO_MUTATION e configuração condicionada.
- validation: JSONs addon e base, host 8.8.0 e consumidores pinados; source e SHA-1 de release, não equivalência física.

## extra-gem-apotheosis-core-solar.md

- identity: IDs dos recursos extra, gema base 8.8.0, blobs, condições, unique e min_purity pinados.
- behavior: PROT_PIERCE multiplicativo, base zero, proteção residual AA.
- parameters: Mapas discretos de pureza e operações originais; composição B/C/clamp e consumidor documentados.
- targeting: Classes extras disjuntas de base e entre si no recorte stock; GemInstance válido, categoria e grupo de slot; alvo nativo.
- costs: Passivo de atributo, sem cast/mana/CD próprios; consumo de gema/estado de socket nativos.
- integration: AdventureEvents → SocketHelper → SocketedGems → GemInstance → codec; adaptação de Curios; NO_MUTATION e configuração condicionada.
- validation: JSONs addon e base, host 8.8.0 e consumidores pinados; source e SHA-1 de release, não equivalência física.

## extra-gem-apotheosis-core-splendor.md

- identity: JSONs base/extra, release, modlist e source pinados.
- behavior: HEALING_RECEIVED e SPIRIT_SPOILS com eventos e fórmulas finais, exclusões e randomização
- parameters: Mapas de pureza, operação, fórmulas e limites no contrato individual e evidência vinculada.
- targeting: Categoria/slot, gates do evento e pureza efetiva; Curios condicionado.
- costs: Custos nativos de socket, arma e carga; sem cast extra.
- integration: Autoridade Apotheosis/AA/Malum/NeoForge; NO_MUTATION, sem mutador homologado.
- validation: Source pinado com blobs, recursos e caminhos reproduzíveis; sem launch/paridade binária.

## extra-gem-apotheosis-core-tyrannical.md

- identity: IDs dos recursos extra, gema base 8.8.0, blobs, condições, unique e min_purity pinados.
- behavior: MultiAttrBonus experiência e luck negativo, composição/loot/XP nativos.
- parameters: Mapas discretos de pureza e operações originais; composição B/C/clamp e consumidor documentados.
- targeting: Classes extras disjuntas de base e entre si no recorte stock; GemInstance válido, categoria e grupo de slot; alvo nativo.
- costs: Passivo de atributo, sem cast/mana/CD próprios; consumo de gema/estado de socket nativos.
- integration: AdventureEvents → SocketHelper → SocketedGems → GemInstance → codec; adaptação de Curios; NO_MUTATION e configuração condicionada.
- validation: JSONs addon e base, host 8.8.0 e consumidores pinados; source e SHA-1 de release, não equivalência física.

## extra-gem-apotheosis-core-warlord.md

- identity: IDs dos recursos extra, gema base 8.8.0, blobs, condições, unique e min_purity pinados.
- behavior: ATTACK_KNOCKBACK Curios e CRIT_CHANCE Malum, consumidores nativos.
- parameters: Mapas discretos de pureza e operações originais; composição B/C/clamp e consumidor documentados.
- targeting: Classes extras disjuntas de base e entre si no recorte stock; GemInstance válido, categoria e grupo de slot; alvo nativo.
- costs: Passivo de atributo, sem cast/mana/CD próprios; consumo de gema/estado de socket nativos.
- integration: AdventureEvents → SocketHelper → SocketedGems → GemInstance → codec; adaptação de Curios; NO_MUTATION e configuração condicionada.
- validation: JSONs addon e base, host 8.8.0 e consumidores pinados; source e SHA-1 de release, não equivalência física.

## extra-gem-apotheosis-overworld-earth.md

- identity: JSONs base/extra, release, modlist e source pinados.
- behavior: MINING_SPEED, Rebound/Capacitor EXISTING, nível efetivo e consumidores de cooldown/carga
- parameters: Mapas de pureza, operação, fórmulas e limites no contrato individual e evidência vinculada.
- targeting: Categoria/slot, gates do evento e pureza efetiva; Curios condicionado.
- costs: Custos nativos de socket, arma e carga; sem cast extra.
- integration: Autoridade Apotheosis/AA/Malum/NeoForge; NO_MUTATION, sem mutador homologado.
- validation: Source pinado com blobs, recursos e caminhos reproduzíveis; sem launch/paridade binária.

## extra-gem-apotheosis-overworld-royalty.md

- identity: JSONs base/extra, release, modlist e source pinados.
- behavior: AllStatsBonus emite 31 modificadores e consumidores vanilla, AA e NeoForge por atributo; Ghost Health sem consumidor nominal nativo, ARROW_VELOCITY com dois passes.
- parameters: Mapas de pureza, operação, fórmulas e limites no contrato individual e evidência vinculada.
- targeting: 14 categorias Curios disjuntas das categorias stock, slot resolvido, pureza mínima flawed e unique por item.
- costs: SocketingRecipe/SocketHelper: custo nativo de socket; sem cast, mana ou cooldown próprio.
- integration: Autoridade Apotheosis/AA/Curios/NeoForge; limites de composição, alcance, cura, dano e projéteis; NO_MUTATION.
- validation: Source pinado com blobs, recursos e caminhos reproduzíveis; sem launch/paridade binária.

## extra-gem-apotheosis-overworld-verdant-ruin.md

- identity: IDs dos recursos extra, gema base 8.8.0, blobs, condições, unique e min_purity pinados.
- behavior: COLD_DAMAGE auxiliar, força, tags físicas, sweep e Slowness após hurt aceito.
- parameters: Mapas discretos de pureza e operações originais; composição B/C/clamp e consumidor documentados.
- targeting: Classes extras disjuntas de base e entre si no recorte stock; GemInstance válido, categoria e grupo de slot; alvo nativo.
- costs: Passivo de atributo, sem cast/mana/CD próprios; consumo de gema/estado de socket nativos.
- integration: AdventureEvents → SocketHelper → SocketedGems → GemInstance → codec; adaptação de Curios; NO_MUTATION e configuração condicionada.
- validation: JSONs addon e base, host 8.8.0 e consumidores pinados; source e SHA-1 de release, não equivalência física.

## extra-gem-apotheosis-the-end-mageslayer.md

- identity: JSONs de extensão e alvo stock 8.8.0 pinados, versões e registry.
- behavior: Seleção de gem bonus por categoria, emissão e consumidores finais delimitados.
- parameters: Pureza discreta, operações, faixas e fórmula nativa comprovadas.
- targeting: Categorias e grupos de slot, portador e gates de cada consumidor.
- costs: Socket/pureza e custos nativos, sem cast próprio.
- integration: Autoridade host/vanilla/NeoForge/Malum, NO_MUTATION.
- validation: Blobs fixados e condições; sem paridade JAR, launch, config ou QA.

## extra-gem-apotheosis-the-nether-blood-lord.md

- identity: IDs dos recursos extra, gema base 8.8.0, blobs, condições, unique e min_purity pinados.
- behavior: BURNING_TIME, ceil de ticks solicitados; não imunidade nem alteração retroativa.
- parameters: Mapas discretos de pureza e operações originais; composição B/C/clamp e consumidor documentados.
- targeting: Classes extras disjuntas de base e entre si no recorte stock; GemInstance válido, categoria e grupo de slot; alvo nativo.
- costs: Passivo de atributo, sem cast/mana/CD próprios; consumo de gema/estado de socket nativos.
- integration: AdventureEvents → SocketHelper → SocketedGems → GemInstance → codec; adaptação de Curios; NO_MUTATION e configuração condicionada.
- validation: JSONs addon e base, host 8.8.0 e consumidores pinados; source e SHA-1 de release, não equivalência física.

## extra-gem-apotheosis-the-nether-inferno.md

- identity: JSONs base/extra, release, modlist e source pinados.
- behavior: LIFE_STEAL direto/físico, Spirit Plunder SINGLE e Spirit Spoils, níveis virtuais e dispatch
- parameters: Mapas de pureza, operação, fórmulas e limites no contrato individual e evidência vinculada.
- targeting: Categoria/slot, gates do evento e pureza efetiva; Curios condicionado.
- costs: Custos nativos de socket, arma e carga; sem cast extra.
- integration: Autoridade Apotheosis/AA/Malum/NeoForge; NO_MUTATION, sem mutador homologado.
- validation: Source pinado com blobs, recursos e caminhos reproduzíveis; sem launch/paridade binária.

## extra-gem-apotheosis-the-nether-molten-breach.md

- identity: Release SHA-1, source and base+extra JSON pinados; não é gema nova.
- behavior: Dispatcher LOW, GemInstance/SocketedGems e DamageReductionBonus; limites de equipamentos convencionais.
- parameters: Purezas discretas 0.025/0.05/0.075/0.10, fator multiplicativo, filtros IS_FIRE e bypass.
- targeting: Categoria resolvida pelo item socketado, validade, exclusão do inventário Curios do dispatcher stock.
- costs: Sem mana, cooldown ou cast; socket/pureza/unique nativos; sem consumo adicional no callback.
- integration: Evento de dano nativo, não atributo; nenhuma leitura inventada de slots Curios; NO_MUTATION.
- validation: Apotheosis 8.8.0, Curios 9.6.1, NeoForge 21.1.250, espelho MC 1.21.1 e mapeamento, sem launch/paridade binária.

## extra-gem-apotheosis-twilight-forest.md

- identity: IDs dos recursos extra, gema base 8.8.0, blobs, condições, unique e min_purity pinados.
- behavior: CRIT_DAMAGE AA, loop crítico e vanillaCritDmg; Twilight condicionado.
- parameters: Mapas discretos de pureza e operações originais; composição B/C/clamp e consumidor documentados.
- targeting: Classes extras disjuntas de base e entre si no recorte stock; GemInstance válido, categoria e grupo de slot; alvo nativo.
- costs: Passivo de atributo, sem cast/mana/CD próprios; consumo de gema/estado de socket nativos.
- integration: AdventureEvents → SocketHelper → SocketedGems → GemInstance → codec; adaptação de Curios; NO_MUTATION e configuração condicionada.
- validation: JSONs addon e base, host 8.8.0 e consumidores pinados; source e SHA-1 de release, não equivalência física.

## extra-gem-apotheosis-twilight-queen.md

- identity: IDs dos recursos extra, gema base 8.8.0, blobs, condições, unique e min_purity pinados.
- behavior: PROJECTILE_DAMAGE AA, direct Projectile + causing LivingEntity; Twilight condicionado.
- parameters: Mapas discretos de pureza e operações originais; composição B/C/clamp e consumidor documentados.
- targeting: Classes extras disjuntas de base e entre si no recorte stock; GemInstance válido, categoria e grupo de slot; alvo nativo.
- costs: Passivo de atributo, sem cast/mana/CD próprios; consumo de gema/estado de socket nativos.
- integration: AdventureEvents → SocketHelper → SocketedGems → GemInstance → codec; adaptação de Curios; NO_MUTATION e configuração condicionada.
- validation: JSONs addon e base, host 8.8.0 e consumidores pinados; source e SHA-1 de release, não equivalência física.

## gear-set-ascent-ars-nouveau-battlemage.md

- identity: ID apothic_compats:ascent/ars_nouveau/battlemage, codec/gate, JSON blob b9b81553c31243472b729eb1a5b4c7d195e23980, registro dos seis itens Ars 5.14.0 e release pinados.
- behavior: BasicBossData → GearSetRegistry → GearSet.apply → WeightedItemStack.apply; sorteio e cópia dos seis slots, distinto da alteração de item pelo invader.
- parameters: Peso 15, quality 0, tag literal, seis stacks de count 1 e peso 10, drop chance omitida/default -1; fórmula de peso Placebo e fallback documentados.
- targeting: Predicados por tag/ID e contexto tier/luck, alvo LivingEntity/Mob recebido pelo gerador, sem targeting de combate.
- costs: Perfil passivo de geração de equipamento; sem mana, cast, charges ou cooldown próprios, spawn e loot host.
- integration: Pontos de observação Placebo/Apotheosis, autoridade de itens Ars e NO_MUTATION; estado de equipamento nativo.
- validation: JSONs e source host/Placebo/Ars pinados por blobs, SHA-1 release sem inferir paridade binária ou QA física.

## gear-set-ascent-cataclysm-black-steel.md

- identity: JSON blob 4ba4a684a149661dce55f7a2d2ce0f6712e5ac04, codec/gate, release e 5 IDs no registro pinado bd09b758f1e217a52a42b5207330655822cdf624.
- behavior: BasicBossData, GearSetRegistry, GearSet.apply e WeightedItemStack.apply encadeados, sorteio/cópia por slot e preservação de slots ausentes.
- parameters: Peso 10, quality zero, quatro opções peso 10, drop chance -1, composição exata e fallback descritos.
- targeting: LivingEntity/Mob recebido pelo gerador; seleção contextual por predicados de tier, tags/IDs e luck.
- costs: Perfil de geração sem mana, charges, cast ou cooldown próprios; host preserva spawn e loot.
- integration: Autoridade Placebo/Apotheosis e item target, sem mutação ou duplicação de geração.
- validation: Source do addon e host pinados, registro target versão 3.33 e todos os IDs confrontados; limites binários e QA explícitos.

## gear-set-ascent-deeperdarker-resonarium.md

- identity: JSON blob af01124c27f9a4d22988051c9b09e9b9b19dd098, codec/gate, release e 8 IDs no registro pinado a085e2f5d4ea77a961f272d6258fc825ef6c89fd.
- behavior: BasicBossData, GearSetRegistry, GearSet.apply e WeightedItemStack.apply encadeados, sorteio/cópia por slot e preservação de slots ausentes.
- parameters: Peso 15, quality zero, quatro opções peso 10, drop chance -1, composição exata e fallback descritos.
- targeting: LivingEntity/Mob recebido pelo gerador; seleção contextual por predicados de tier, tags/IDs e luck.
- costs: Perfil de geração sem mana, charges, cast ou cooldown próprios; host preserva spawn e loot.
- integration: Autoridade Placebo/Apotheosis e item target, sem mutação ou duplicação de geração.
- validation: Source do addon e host pinados, registro target versão 1.4.1 e todos os IDs confrontados; limites binários e QA explícitos.

## gear-set-frontier-ars-nouveau-arcanist.md

- identity: ID apothic_compats:frontier/ars_nouveau/arcanist, codec/gate, JSON blob 27ff05316ca3f7f6736bd606520a7769cc238a20, registro dos seis itens Ars 5.14.0 e release pinados.
- behavior: BasicBossData → GearSetRegistry → GearSet.apply → WeightedItemStack.apply; sorteio e cópia dos seis slots, distinto da alteração de item pelo invader.
- parameters: Peso 15, quality 0, tag literal, seis stacks de count 1 e peso 10, drop chance omitida/default -1; fórmula de peso Placebo e fallback documentados.
- targeting: Predicados por tag/ID e contexto tier/luck, alvo LivingEntity/Mob recebido pelo gerador, sem targeting de combate.
- costs: Perfil passivo de geração de equipamento; sem mana, cast, charges ou cooldown próprios, spawn e loot host.
- integration: Pontos de observação Placebo/Apotheosis, autoridade de itens Ars e NO_MUTATION; estado de equipamento nativo.
- validation: JSONs e source host/Placebo/Ars pinados por blobs, SHA-1 release sem inferir paridade binária ou QA física.

## gear-set-frontier-ars-nouveau-sorcerer.md

- identity: ID apothic_compats:frontier/ars_nouveau/sorcerer, codec/gate, JSON blob c45219d4fa1590020a8ed3790d7fd5a7a1780918, registro dos seis itens Ars 5.14.0 e release pinados.
- behavior: BasicBossData → GearSetRegistry → GearSet.apply → WeightedItemStack.apply; sorteio e cópia dos seis slots, distinto da alteração de item pelo invader.
- parameters: Peso 15, quality 0, tag literal, seis stacks de count 1 e peso 10, drop chance omitida/default -1; fórmula de peso Placebo e fallback documentados.
- targeting: Predicados por tag/ID e contexto tier/luck, alvo LivingEntity/Mob recebido pelo gerador, sem targeting de combate.
- costs: Perfil passivo de geração de equipamento; sem mana, cast, charges ou cooldown próprios, spawn e loot host.
- integration: Pontos de observação Placebo/Apotheosis, autoridade de itens Ars e NO_MUTATION; estado de equipamento nativo.
- validation: JSONs e source host/Placebo/Ars pinados por blobs, SHA-1 release sem inferir paridade binária ou QA física.

## gear-set-summit-deeperdarker-warden.md

- identity: JSON blob 4b90fd03b75e8d7ce0110fd10f6d49ac9cc787dd, codec/gate, release e 8 IDs no registro pinado a085e2f5d4ea77a961f272d6258fc825ef6c89fd.
- behavior: BasicBossData, GearSetRegistry, GearSet.apply e WeightedItemStack.apply encadeados, sorteio/cópia por slot e preservação de slots ausentes.
- parameters: Peso 15, quality zero, quatro opções peso 10, drop chance -1, composição exata e fallback descritos.
- targeting: LivingEntity/Mob recebido pelo gerador; seleção contextual por predicados de tier, tags/IDs e luck.
- costs: Perfil de geração sem mana, charges, cast ou cooldown próprios; host preserva spawn e loot.
- integration: Autoridade Placebo/Apotheosis e item target, sem mutação ou duplicação de geração.
- validation: Source do addon e host pinados, registro target versão 1.4.1 e todos os IDs confrontados; limites binários e QA explícitos.

## gem-ars-nouveau-mana.md

- identity: ID, hash release e blobs JSON base/extra, atributos/efeito registrados no target.
- behavior: GemBonus dispatch, ManaUtil, IDamageEffect, WARDING event e FreezingEffect corroborados.
- parameters: Mapas exatos por pureza, composição, cooldown receptor, clamps e fórmula freeze.
- targeting: Categorias, holder, pureza mínima, unique, mod gates, alvo LivingEntity.
- costs: Smithing/socketing nativo, ausência de cast próprio e cooldown sem reemissão.
- integration: Authority de Ars, Apotheosis e Curios; preservar cap, dano, proc, efeitos.
- validation: Revisões pinadas, evidência vanilla terceira delimitada, limites de loader/QA.

## gem-malum-etheric.md

- identity: JSONs da gema e extensão Curios, release e revisão fonte pinados.
- behavior: Fire Damage, Fiery Embrace, Soul Ward Capacity e consumidores da Ressonância Arcana delimitados.
- parameters: Mapas discretos, R efetivo, duração/amplificador, fórmulas dos consumidores e cap Ward.
- targeting: Categoria/slot, gates do evento e pureza efetiva; Curios condicionado.
- costs: Custos nativos de socket, ataque, carga e efeitos; sem cast extra.
- integration: Authority Malum/Apotheosis/Curios/NeoForge; sem hook mutador homologado.
- validation: Source pinado com blobs, recursos e caminhos reproduzíveis; sem launch/paridade binária.

## gem-malum-soul-stained.md

- identity: JSONs da gema e extensão Curios, release e revisão fonte pinados.
- behavior: Ascension: gravidade e LivingFallEvent; Scythe Proficiency, Spirit Spoils, Geas Limit e capacidade de carga com consumidores comprovados.
- parameters: Mapas discretos de pureza, amplificador, fórmula da gravidade, divisão de distância, ceil do limite de Geas e segmentos de carga.
- targeting: Categoria/slot, gates do evento e pureza efetiva; Curios condicionado.
- costs: Custos nativos de socket, arma e carga; sem cast extra.
- integration: Authority Malum/Apotheosis/Curios/NeoForge; sem hook mutador homologado.
- validation: Source pinado com blobs, recursos e caminhos reproduzíveis; sem launch/paridade binária.

## gem-malum-thief.md

- identity: JSONs da gema e extensão Curios, release e revisão fonte pinados.
- behavior: Life Steal, Charge Capacity, Echoing Arcana, Ward recovery/capacity, Malignant Conversion e CDR Iron's delimitados.
- parameters: Mapas discretos, MultiAttrBonus, R efetivo, fórmulas de recuperação/conversão e softcap CDR.
- targeting: Categoria/slot, gates do evento e pureza efetiva; Curios condicionado.
- costs: Custos nativos de socket, ataque, carga e efeitos; sem cast extra.
- integration: Authority Malum/Apotheosis/Curios/NeoForge; sem hook mutador homologado.
- validation: Source pinado com blobs, recursos e caminhos reproduzíveis; sem launch/paridade binária.

## invader-alexscaves-brainiac.md

- identity: JSON pinado e registro/classe do alvo no JAR 1.0.10.
- behavior: Host e consumidor delimitados por bytecode, incluindo rotas que não usam atributo efetivo.
- parameters: Stats, operações, StepFunction e bases explícitas exatas do builder.
- targeting: Gates Monster original, dimensão, seleção, AABB, filtros do target.
- costs: Cooldown de grupo, chance/tier, gear/loot host; sem mana/cast próprio.
- integration: Autoridade host e target, estados, NBT e NO_MUTATION.
- validation: JSON pinado, JAR target SHA-256 e ZIP verificados, offsets reproduzíveis; sem QA físico.

## invader-alexscaves-caniac.md

- identity: JSON e JAR publisher, registry Caniac e builder.
- behavior: Spin efetivo, ataque fixo, filtros, ACCompat e possession demonstrados.
- parameters: Bases, dano×1.5, chance .1, geometria e velocidade.
- targeting: Player/HurtByTarget, AABB, distância, exclusões e friendly fire.
- costs: Chance/tier/gear/loot host; sem mana/cast.
- integration: Autoridade host e mob, ID sincronizado, NO_MUTATION.
- validation: JAR/ZIP hashes, offsets e source pinado.

## invader-alexscaves-corrodent.md

- identity: JSON pinado e registro/classe do alvo no JAR 1.0.10.
- behavior: Host e consumidor delimitados por bytecode, incluindo rotas que não usam atributo efetivo.
- parameters: Stats, operações, StepFunction e bases explícitas exatas do builder.
- targeting: Gates Monster original, dimensão, seleção, AABB, filtros do target.
- costs: Cooldown de grupo, chance/tier, gear/loot host; sem mana/cast próprio.
- integration: Autoridade host e target, estados, NBT e NO_MUTATION.
- validation: JSON pinado, JAR target SHA-256 e ZIP verificados, offsets reproduzíveis; sem QA físico.

## invader-alexscaves-deep-one-knight.md

- identity: JSON, registry, builder e publisher exatos.
- behavior: DeepOneKnight, consumidores comuns e TridentEntity 1.21.1.
- parameters: Melee, janelas, velocidade, inaccuracy, dano fixo base e gates.
- targeting: Alianças, LoS, distâncias, colisão e owner.
- costs: Gates/tier/cooldown host; sem mana; substituição de mão/recuperação.
- integration: ATTACK_DAMAGE efetivo vs rota tridente independente, perda de stack e persistência.
- validation: ZIP SHA-exato, espelho vanilla pinado e patches NeoForge confrontados; NO_MUTATION.

## invader-alexscaves-deep-one-mage.md

- identity: JSON, registry, builder and publisher exatos.
- behavior: Spin, Wave, WaterBolt, Bubbled e consumidores comuns.
- parameters: Janelas, cooldowns, dano, movimento, homing e duração.
- targeting: Alianças, LoS, AABB, owner e colisão/evento.
- costs: Gates, tier e cooldown host; sem mana.
- integration: Consumo ATTACK_DAMAGE no spin e rotas fixas independentes; persistência.
- validation: ZIP SHA-exato, javap e offsets; NO_MUTATION.

## invader-alexscaves-deep-one.md

- identity: JSON publisher, registro e builder no JAR target exato.
- behavior: Melee, fuga, barter e reputação; goal/base/altar/submarine/InkBomb.
- parameters: ATTACK_DAMAGE efetivo, janelas, distâncias, cooldowns, clamp e duração de efeitos.
- targeting: Alianças, hostilidade, LoS, distância, player e veículo.
- costs: Gates/tier/cooldown host; sem mana; troca autônoma delimitada.
- integration: Consumidor de atributo, estado mundial e separação de loot/gear/cast.
- validation: ZIP SHA-exato, offsets e fonte/artefato pinados, NO_MUTATION.

## invader-alexscaves-ferrouslime.md

- identity: JSON, hash publisher, registry e bases do target exato.
- behavior: MeleeGoal, tick, FormGoal e split/remove.
- parameters: Atributos, tamanho logarítmico, dano fixo, cooldown e limites de merge.
- targeting: MobTarget3DGoal<Player>, AABB, LoS e HurtByTargetGoal.
- costs: Chance/tier/cooldown do host; sem mana própria.
- integration: Merge e split não propagam automaticamente marcas/modifiers; boundaries e lifecycle.
- validation: JAR SHA-exato, ZIPs e offsets, NO_MUTATION.

## invader-alexscaves-gammaroach.md

- identity: JSON pinado e registro/classe do alvo no JAR 1.0.10.
- behavior: Host e consumidor delimitados por bytecode, incluindo rotas que não usam atributo efetivo.
- parameters: Stats, operações, StepFunction e bases explícitas exatas do builder.
- targeting: Gates Monster original, dimensão, seleção, AABB, filtros do target.
- costs: Cooldown de grupo, chance/tier, gear/loot host; sem mana/cast próprio.
- integration: Autoridade host e target, estados, NBT e NO_MUTATION.
- validation: JSON pinado, JAR target SHA-256 e ZIP verificados, offsets reproduzíveis; sem QA físico.

## invader-alexscaves-gossamer.md

- identity: JSON pinado e registro/classe do alvo no JAR 1.0.10.
- behavior: Host e consumidor delimitados por bytecode, incluindo rotas que não usam atributo efetivo.
- parameters: Stats, operações, StepFunction e bases explícitas exatas do builder.
- targeting: Gates Monster original, dimensão, seleção, AABB, filtros do target.
- costs: Cooldown de grupo, chance/tier, gear/loot host; sem mana/cast próprio.
- integration: Autoridade host e target, estados, NBT e NO_MUTATION.
- validation: JSON pinado, JAR target SHA-256 e ZIP verificados, offsets reproduzíveis; sem QA físico.

## invader-alexscaves-grottoceratops.md

- identity: JSON, SHA publisher e registry/bases do JAR alvo exato.
- behavior: MeleeGoal, tick, hurt, EatPlantsGoal e DinosaurEntity.
- parameters: Dano efetivo ×1/1.5, janelas, knockback, cura e resistência.
- targeting: Retaliação, classe excluída, LoS e distâncias por larguras.
- costs: Gates/tiers/cooldown host; sem mana própria.
- integration: Consumo de atributo efetivo, cura, estado, efeitos de bloco e fronteira de reprodução.
- validation: JAR SHA-exato, ZIPs verificados e callsites, NO_MUTATION.

## invader-alexscaves-gummy-bear.md

- identity: JSON pinado e registro/classe do alvo no JAR 1.0.10.
- behavior: Host e consumidor delimitados por bytecode, incluindo rotas que não usam atributo efetivo.
- parameters: Stats, operações, StepFunction e bases explícitas exatas do builder.
- targeting: Gates Monster original, dimensão, seleção, AABB, filtros do target.
- costs: Cooldown de grupo, chance/tier, gear/loot host; sem mana/cast próprio.
- integration: Autoridade host e target, estados, NBT e NO_MUTATION.
- validation: JSON pinado, JAR target SHA-256 e ZIP verificados, offsets reproduzíveis; sem QA físico.

## invader-alexscaves-licowitch.md

- identity: Caldeirão: modo Witch, consumo, estado persistente e não atribuição de conversão ao invader. Evidência estática e limites detalhados na ficha; JAR target SHA-256 verificado e dados do addon comparados.
- behavior: Caldeirão: modo Witch, consumo, estado persistente e não atribuição de conversão ao invader. Evidência estática e limites detalhados na ficha; JAR target SHA-256 verificado e dados do addon comparados.
- parameters: Caldeirão: modo Witch, consumo, estado persistente e não atribuição de conversão ao invader. Evidência estática e limites detalhados na ficha; JAR target SHA-256 verificado e dados do addon comparados.
- targeting: Caldeirão: modo Witch, consumo, estado persistente e não atribuição de conversão ao invader. Evidência estática e limites detalhados na ficha; JAR target SHA-256 verificado e dados do addon comparados.
- costs: Caldeirão: modo Witch, consumo, estado persistente e não atribuição de conversão ao invader. Evidência estática e limites detalhados na ficha; JAR target SHA-256 verificado e dados do addon comparados.
- integration: Caldeirão: modo Witch, consumo, estado persistente e não atribuição de conversão ao invader. Evidência estática e limites detalhados na ficha; JAR target SHA-256 verificado e dados do addon comparados.
- validation: Caldeirão: modo Witch, consumo, estado persistente e não atribuição de conversão ao invader. Evidência estática e limites detalhados na ficha; JAR target SHA-256 verificado e dados do addon comparados.

## invader-alexscaves-magnetron.md

- identity: JSON pinado, registry e builder, SHA-1/SHA-256 do target.
- behavior: MeleeGoal, tick, hurt, transformação, partes e retorno de blocos.
- parameters: Bases, cooldowns, dano por pose, knockback e geometria.
- targeting: Goals, distância, AABB, filtros de aliado/Magnetron.
- costs: Gates e tiers do host; cooldown nativo, sem mana própria.
- integration: Modificadores host, bases redefinidas, multipart generic e world safety; fail-closed.
- validation: ZIP 16468193764 SHA-256, javap e offsets; NO_MUTATION.

## invader-alexscaves-teletor.md

- identity: JSON/JAR addon, registry/atributos Teletor.
- behavior: Não criação de arma no Invader; weapon condicional e consumidor.
- parameters: Bases, fórmula de arma e chance/nível condicional.
- targeting: MeleeGoal exige arma e alvo vivo; Player/HurtByTarget.
- costs: Chance/tier host, arma/item/durabilidade condicionados; sem mana.
- integration: WeaponUUID/id, owner/controller e autoridade host.
- validation: JAR/ZIP hashes, offsets e source pinado.

## invader-alexscaves-tremorsaurus.md

- identity: ZIP 16479856762 SHA-256 conferido; javap target 1.0.10, PrehistoricMixtureItem e consumidores documentados na ficha, contrato host pinado.
- behavior: ZIP 16479856762 SHA-256 conferido; javap target 1.0.10, PrehistoricMixtureItem e consumidores documentados na ficha, contrato host pinado.
- parameters: ZIP 16479856762 SHA-256 conferido; javap target 1.0.10, PrehistoricMixtureItem e consumidores documentados na ficha, contrato host pinado.
- targeting: ZIP 16479856762 SHA-256 conferido; javap target 1.0.10, PrehistoricMixtureItem e consumidores documentados na ficha, contrato host pinado.
- costs: ZIP 16479856762 SHA-256 conferido; javap target 1.0.10, PrehistoricMixtureItem e consumidores documentados na ficha, contrato host pinado.
- integration: ZIP 16479856762 SHA-256 conferido; javap target 1.0.10, PrehistoricMixtureItem e consumidores documentados na ficha, contrato host pinado.
- validation: ZIP 16479856762 SHA-256 conferido; javap target 1.0.10, PrehistoricMixtureItem e consumidores documentados na ficha, contrato host pinado.

## invader-alexscaves-underzealot.md

- identity: JSON pinado e registro/classe do alvo no JAR 1.0.10.
- behavior: Host e consumidor delimitados por bytecode, incluindo rotas que não usam atributo efetivo.
- parameters: Stats, operações, StepFunction e bases explícitas exatas do builder.
- targeting: Gates Monster original, dimensão, seleção, AABB, filtros do target.
- costs: Cooldown de grupo, chance/tier, gear/loot host; sem mana/cast próprio.
- integration: Autoridade host e target, estados, NBT e NO_MUTATION.
- validation: JSON pinado, JAR target SHA-256 e ZIP verificados, offsets reproduzíveis; sem QA físico.

## invader-alexscaves-vallumraptor.md

- identity: ZIP 16479856762 SHA-256 conferido; javap target 1.0.10, PrehistoricMixtureItem e consumidores documentados na ficha, contrato host pinado.
- behavior: ZIP 16479856762 SHA-256 conferido; javap target 1.0.10, PrehistoricMixtureItem e consumidores documentados na ficha, contrato host pinado.
- parameters: ZIP 16479856762 SHA-256 conferido; javap target 1.0.10, PrehistoricMixtureItem e consumidores documentados na ficha, contrato host pinado.
- targeting: ZIP 16479856762 SHA-256 conferido; javap target 1.0.10, PrehistoricMixtureItem e consumidores documentados na ficha, contrato host pinado.
- costs: ZIP 16479856762 SHA-256 conferido; javap target 1.0.10, PrehistoricMixtureItem e consumidores documentados na ficha, contrato host pinado.
- integration: ZIP 16479856762 SHA-256 conferido; javap target 1.0.10, PrehistoricMixtureItem e consumidores documentados na ficha, contrato host pinado.
- validation: ZIP 16479856762 SHA-256 conferido; javap target 1.0.10, PrehistoricMixtureItem e consumidores documentados na ficha, contrato host pinado.

## invader-alexscaves-watcher.md

- identity: JSON pinado e registro/classe do alvo no JAR 1.0.10.
- behavior: Host e consumidor delimitados por bytecode, incluindo rotas que não usam atributo efetivo.
- parameters: Stats, operações, StepFunction e bases explícitas exatas do builder.
- targeting: Gates Monster original, dimensão, seleção, AABB, filtros do target.
- costs: Cooldown de grupo, chance/tier, gear/loot host; sem mana/cast próprio.
- integration: Autoridade host e target, estados, NBT e NO_MUTATION.
- validation: JSON pinado, JAR target SHA-256 e ZIP verificados, offsets reproduzíveis; sem QA físico.

## invader-alexsmobs-bunfungus.md

- identity: JSON pinado e registro/classe do alvo no JAR 2.1.13.
- behavior: Host e consumidor delimitados por bytecode, incluindo rotas que não usam atributo efetivo.
- parameters: Stats, operações, StepFunction e bases explícitas exatas do builder.
- targeting: Gates Monster original, dimensão, seleção, AABB, filtros do target.
- costs: Cooldown de grupo, chance/tier, gear/loot host; sem mana/cast próprio.
- integration: Autoridade host e target, estados, NBT e NO_MUTATION.
- validation: JSON pinado, JAR target SHA-256 e ZIP verificados, offsets reproduzíveis; sem QA físico.

## invader-alexsmobs-cosmaw.md

- identity: JSON pinado e registro/classe do alvo no JAR 2.1.13.
- behavior: Host e consumidor delimitados por bytecode, incluindo rotas que não usam atributo efetivo.
- parameters: Stats, operações, StepFunction e bases explícitas exatas do builder.
- targeting: Gates Monster original, dimensão, seleção, AABB, filtros do target.
- costs: Cooldown de grupo, chance/tier, gear/loot host; sem mana/cast próprio.
- integration: Autoridade host e target, estados, NBT e NO_MUTATION.
- validation: JSON pinado, JAR target SHA-256 e ZIP verificados, offsets reproduzíveis; sem QA físico.

## invader-alexsmobs-crimson-mosquito.md

- identity: ZIP 16476022113 SHA-exato; javap target 2.1.13, consumidores e contrato host na ficha.
- behavior: ZIP 16476022113 SHA-exato; javap target 2.1.13, consumidores e contrato host na ficha.
- parameters: ZIP 16476022113 SHA-exato; javap target 2.1.13, consumidores e contrato host na ficha.
- targeting: ZIP 16476022113 SHA-exato; javap target 2.1.13, consumidores e contrato host na ficha.
- costs: ZIP 16476022113 SHA-exato; javap target 2.1.13, consumidores e contrato host na ficha.
- integration: ZIP 16476022113 SHA-exato; javap target 2.1.13, consumidores e contrato host na ficha.
- validation: ZIP 16476022113 SHA-exato; javap target 2.1.13, consumidores e contrato host na ficha.

## invader-alexsmobs-dropbear.md

- identity: JSON pinado e registro/classe do alvo no JAR 2.1.13.
- behavior: Host e consumidor delimitados por bytecode, incluindo rotas que não usam atributo efetivo.
- parameters: Stats, operações, StepFunction e bases explícitas exatas do builder.
- targeting: Gates Monster original, dimensão, seleção, AABB, filtros do target.
- costs: Cooldown de grupo, chance/tier, gear/loot host; sem mana/cast próprio.
- integration: Autoridade host e target, estados, NBT e NO_MUTATION.
- validation: JSON pinado, JAR target SHA-256 e ZIP verificados, offsets reproduzíveis; sem QA físico.

## invader-alexsmobs-enderiophage.md

- identity: JSON pinado, builder, registry, goals, rideTick e EffectEnderFlu; ZIP 16476022113 SHA-256 e javap offsets. NO_MUTATION.
- behavior: JSON pinado, builder, registry, goals, rideTick e EffectEnderFlu; ZIP 16476022113 SHA-256 e javap offsets. NO_MUTATION.
- parameters: JSON pinado, builder, registry, goals, rideTick e EffectEnderFlu; ZIP 16476022113 SHA-256 e javap offsets. NO_MUTATION.
- targeting: JSON pinado, builder, registry, goals, rideTick e EffectEnderFlu; ZIP 16476022113 SHA-256 e javap offsets. NO_MUTATION.
- costs: JSON pinado, builder, registry, goals, rideTick e EffectEnderFlu; ZIP 16476022113 SHA-256 e javap offsets. NO_MUTATION.
- integration: JSON pinado, builder, registry, goals, rideTick e EffectEnderFlu; ZIP 16476022113 SHA-256 e javap offsets. NO_MUTATION.
- validation: JSON pinado, builder, registry, goals, rideTick e EffectEnderFlu; ZIP 16476022113 SHA-256 e javap offsets. NO_MUTATION.

## invader-alexsmobs-froststalker.md

- identity: JSON pinado, registry, builder e SHA-exato.
- behavior: hurt, tick, doHurtTarget, FroststalkerAIMelee e IceShard.
- parameters: Bases, duração, alcance, contagem de shards, movimento e dano.
- targeting: Goals, liderança, LoS, colisões e filtros de owner/shard.
- costs: Tier host, estado shaking e perseguir; sem mana.
- integration: ATTACK_DAMAGE efetivo no melee, dano fixo nos shards e bases redefinidas.
- validation: ZIP 16467459860 SHA-256, javap, offsets; NO_MUTATION.

## invader-alexsmobs-gorilla.md

- identity: JSON publisher e registry/builder exatos.
- behavior: Melee animation, tick, charge, hurt e tame.
- parameters: Dano por base, resets silverback, timers, chance tame e filtros.
- targeting: Retaliação, owner goals e aquisição por olhar.
- costs: Chance/tier/cooldown host; sem mana do addon.
- integration: Base/efetivo, gear/owner e limites de runtime.
- validation: ZIP SHA-exato, callsites e limites explícitos; NO_MUTATION.

## invader-alexsmobs-grizzly-bear.md

- identity: JSON pinado, registry, builder e SHA-exato.
- behavior: MeleeAttackGoal, tick, hurt, onGetItem e mobInteract.
- parameters: Bases, janelas de golpes, knockback, dano recebido, duração e chance de tame.
- targeting: Goals, retaliação, owner/aliados, lastHurtMob do passageiro.
- costs: Tier host, tempo de alimentação e consumo de stack; sem mana.
- integration: AMCompat→Mob, atributos efetivos, montaria, ownership e persistência.
- validation: ZIP 16467459860 SHA-256, javap e offsets; NO_MUTATION.

## invader-alexsmobs-guster.md

- identity: JSON/JAR, registry GUSTER/bakeAttributes.
- behavior: MeleeGoal, captura, lift, spit e consumidor SandShot; redução de dano recebida.
- parameters: Bases/perfil, fórmulas lift, disparo, dano fixo e resistência.
- targeting: Player/villager, retaliação, lift item/entidade, filtros colisão.
- costs: Chance/tier host, timers lift/spit; sem mana/munição.
- integration: Entity não Projectile, owner UUID/id, variante/loot, fronteira de atributos.
- validation: Hashes JAR/ZIP, offsets, sem QA físico.

## invader-alexsmobs-murmur.md

- identity: JSON, registry e builders de corpo/cabeça no target SHA-exato.
- behavior: Spawn autônomo da cabeça, AttackGoal, hurt e remoção.
- parameters: Bases, distância, cooldown, dano fixo 5 e redirecionamento 0,5.
- targeting: Alvos Player/Villager, retaliação, sincronização com corpo, LoS.
- costs: Gates e tier host; sem mana; cooldown nativo em ticks.
- integration: Modificadores no corpo não propagados por criação da cabeça; autoria e NBT separados.
- validation: ZIP 16464455523, javap, offsets; NO_MUTATION.

## invader-alexsmobs-rocky-roller.md

- identity: JSON, registry, builder e target SHA-exato.
- behavior: AIMelee, AIRollIdle, handleRoll, tick/hurt e Earthquake.
- parameters: Bases, dano de contato, cooldown, movimento, AABB, efeito e geometria do ramo de blocos.
- targeting: Alvos Player/Villager, retaliação, filtro de contato e AABB de Earthquake.
- costs: Gates e tier host; sem mana; cooldown e contador nativos.
- integration: Dano fixo não lê ATTACK_DAMAGE; authority host/target e world safety; sem hook.
- validation: ZIP 16467459860, SHA-256, javap e offsets; NO_MUTATION.

## invader-alexsmobs-skreecher.md

- identity: Registry, builder, JSON publisher e JAR exato.
- behavior: FollowTargetGoal, clapping, hurt, Warden e persistência.
- parameters: AABB, cooldown, flags, anger, config e tag.
- targeting: Selector vanilla, override de AABB, filtros e LoS.
- costs: Gates/tier/cooldown host; sem mana.
- integration: Grito, GameEvent, spawn distinto sem marks e config variável.
- validation: Dois ZIPs exatos, offsets, NO_MUTATION.

## invader-alexsmobs-straddler.md

- identity: JSON pinado, JAR publisher e registry STRADDLER/bakeAttributes.
- behavior: Goal/animação e criação de Stradpole, impacto, autoria e ciclo de vida.
- parameters: Bases, valores de perfil, speed/alcance/cooldown, dano fixo 3 e knockback, ricochete e despawn.
- targeting: Seletores, visão, exclusões de colisão, parent e alvo LivingEntity.
- costs: Chance/tier do host; sem débito de munição, escudo condicional.
- integration: WaterAnimal não Projectile, NBT/UUID, fronteira de consumo e NO_MUTATION.
- validation: Hash JAR/ZIP e offsets de bytecode, sem QA físico.

## invader-alexsmobs-tarantula-hawk.md

- identity: ZIP 16476022113 SHA-exato; javap target 2.1.13, consumidores e contrato host na ficha.
- behavior: ZIP 16476022113 SHA-exato; javap target 2.1.13, consumidores e contrato host na ficha.
- parameters: ZIP 16476022113 SHA-exato; javap target 2.1.13, consumidores e contrato host na ficha.
- targeting: ZIP 16476022113 SHA-exato; javap target 2.1.13, consumidores e contrato host na ficha.
- costs: ZIP 16476022113 SHA-exato; javap target 2.1.13, consumidores e contrato host na ficha.
- integration: ZIP 16476022113 SHA-exato; javap target 2.1.13, consumidores e contrato host na ficha.
- validation: ZIP 16476022113 SHA-exato; javap target 2.1.13, consumidores e contrato host na ficha.

## invader-alexsmobs-warped-mosco.md

- identity: JSON pinado e registro/classe do alvo no JAR 2.1.13.
- behavior: Host e consumidor delimitados por bytecode, incluindo rotas que não usam atributo efetivo.
- parameters: Stats, operações, StepFunction e bases explícitas exatas do builder.
- targeting: Gates Monster original, dimensão, seleção, AABB, filtros do target.
- costs: Cooldown de grupo, chance/tier, gear/loot host; sem mana/cast próprio.
- integration: Autoridade host e target, estados, NBT e NO_MUTATION.
- validation: JSON pinado, JAR target SHA-256 e ZIP verificados, offsets reproduzíveis; sem QA físico.

## invader-ars-nouveau-defender.md

- identity: IDs regular/ancient, codec, gate e blobs bd0ba8a0bf320bf8ec7d5d6582bc358f08caf585/8bac23c799c070105ad0d9b1213628036f574b18; registry Ars 5.14.0 e release pinados.
- behavior: Spawn contextual, registry/constraints/rarity, criação de entidade, efeitos, atributos permanentes, gear e loot/NBT encadeados.
- parameters: Pesos por tier/luck, stats por raridade, step functions, chance/amplifier/duração de efeito, enchant chance/níveis e dados Ancient explícitos.
- targeting: Contexto jogador, spawn NATURAL/CHUNK_GENERATION de Monster, dimensão/superfície e entidade Ars registrada; sem targeting de cast.
- costs: Sem mana, charges ou custo de ação próprios; cooldown de spawn e progressão tier pertencem ao host.
- integration: Autoridade Apotheosis/Placebo e entidade Ars; observação de registry, spawn e NBT sem mutação ou duplicação de loot.
- validation: Blobs JSON/source host e Ars, regras e raridades stock confrontados; fonte exata e SHA-1 declarado, sem QA/config/paridade binária.

## invader-ars-nouveau-hunter.md

- identity: IDs regular/ancient, codec, gate e blobs 18e3fd491000ab576b28d7d41dffc8def788c58f/598740e1db1f78dea7d14aafe268cee5f336cc2f; registry Ars 5.14.0 e release pinados.
- behavior: Spawn contextual, registry/constraints/rarity, criação de entidade, efeitos, atributos permanentes, gear e loot/NBT encadeados.
- parameters: Pesos por tier/luck, stats por raridade, step functions, chance/amplifier/duração de efeito, enchant chance/níveis e dados Ancient explícitos.
- targeting: Contexto jogador, spawn NATURAL/CHUNK_GENERATION de Monster, dimensão/superfície e entidade Ars registrada; sem targeting de cast.
- costs: Sem mana, charges ou custo de ação próprios; cooldown de spawn e progressão tier pertencem ao host.
- integration: Autoridade Apotheosis/Placebo e entidade Ars; observação de registry, spawn e NBT sem mutação ou duplicação de loot.
- validation: Blobs JSON/source host e Ars, regras e raridades stock confrontados; fonte exata e SHA-1 declarado, sem QA/config/paridade binária.

## invader-ars-nouveau-stalker.md

- identity: IDs regular/ancient, codec, gate e blobs 0047c9ad953127cd1ef8d93fdc78851bd7ead2b8/9a3ad1347724c56a75249b8733af77e61b5df3a8; registry Ars 5.14.0 e release pinados.
- behavior: Spawn contextual, registry/constraints/rarity, criação de entidade, efeitos, atributos permanentes, gear e loot/NBT encadeados.
- parameters: Pesos por tier/luck, stats por raridade, step functions, chance/amplifier/duração de efeito, enchant chance/níveis e dados Ancient explícitos.
- targeting: Contexto jogador, spawn NATURAL/CHUNK_GENERATION de Monster, dimensão/superfície e entidade Ars registrada; sem targeting de cast.
- costs: Sem mana, charges ou custo de ação próprios; cooldown de spawn e progressão tier pertencem ao host.
- integration: Autoridade Apotheosis/Placebo e entidade Ars; observação de registry, spawn e NBT sem mutação ou duplicação de loot.
- validation: Blobs JSON/source host e Ars, regras e raridades stock confrontados; fonte exata e SHA-1 declarado, sem QA/config/paridade binária.

## invader-born-in-chaos-v1-bloody-gladfly.md

- identity: Registry/builder, JSON publisher e hashes target.
- behavior: Melee, goals, baseTick, hurt, finalizeSpawn e morte.
- parameters: Atributos, reach, efeitos e predicado natural.
- targeting: Player, Cow, Horse, retaliação e REGENERATION no próprio mob.
- costs: Chance/tier/cooldown host; sem mana.
- integration: Efeitos naturais não presumidos no createBoss e contrato de dano vanilla.
- validation: ZIP SHA-exato e offsets; NO_MUTATION.

## invader-born-in-chaos-v1-bone-imp.md

- identity: JSON pinado, registry e classe BoneImp exatos, JAR addon e alvo verificados.
- behavior: Goal melee stock, gates de dano, persistência e seleção.
- parameters: Stats host e bases, alcance quadrático dependente de largura.
- targeting: Player, HurtByTarget, LoS, cooldown, filtros; spawn host.
- costs: Chance/tier/gear host; sem mana/cast próprio.
- integration: Autoridade host e mob; NBT Texture e marcas host; sem mutação.
- validation: JAR target/addon, ZIP e offsets JVM verificados; sem QA físico.

## invader-born-in-chaos-v1-bonescaller.md

- identity: ZIP 16480050762 SHA-256 conferido; javap 1.7.6, ranged, projectile, procedures, gates e consumidores documentados na ficha.
- behavior: ZIP 16480050762 SHA-256 conferido; javap 1.7.6, ranged, projectile, procedures, gates e consumidores documentados na ficha.
- parameters: ZIP 16480050762 SHA-256 conferido; javap 1.7.6, ranged, projectile, procedures, gates e consumidores documentados na ficha.
- targeting: ZIP 16480050762 SHA-256 conferido; javap 1.7.6, ranged, projectile, procedures, gates e consumidores documentados na ficha.
- costs: ZIP 16480050762 SHA-256 conferido; javap 1.7.6, ranged, projectile, procedures, gates e consumidores documentados na ficha.
- integration: ZIP 16480050762 SHA-256 conferido; javap 1.7.6, ranged, projectile, procedures, gates e consumidores documentados na ficha.
- validation: ZIP 16480050762 SHA-256 conferido; javap 1.7.6, ranged, projectile, procedures, gates e consumidores documentados na ficha.

## invader-born-in-chaos-v1-dark-vortex.md

- identity: Contrato causal individual: identidade, JSON pinado, builder e goals; JAR target SHA-exato, procedures, projétil e consumidores de atributos pinados. NO_MUTATION.
- behavior: Contrato causal individual: identidade, JSON pinado, builder e goals; JAR target SHA-exato, procedures, projétil e consumidores de atributos pinados. NO_MUTATION.
- parameters: Contrato causal individual: identidade, JSON pinado, builder e goals; JAR target SHA-exato, procedures, projétil e consumidores de atributos pinados. NO_MUTATION.
- targeting: Contrato causal individual: identidade, JSON pinado, builder e goals; JAR target SHA-exato, procedures, projétil e consumidores de atributos pinados. NO_MUTATION.
- costs: Contrato causal individual: identidade, JSON pinado, builder e goals; JAR target SHA-exato, procedures, projétil e consumidores de atributos pinados. NO_MUTATION.
- integration: Contrato causal individual: identidade, JSON pinado, builder e goals; JAR target SHA-exato, procedures, projétil e consumidores de atributos pinados. NO_MUTATION.
- validation: Contrato causal individual: identidade, JSON pinado, builder e goals; JAR target SHA-exato, procedures, projétil e consumidores de atributos pinados. NO_MUTATION.

## invader-born-in-chaos-v1-dire-hound-leader.md

- identity: ZIP 16480050762 SHA-256 conferido; javap target 1.7.6, procedures e consumidores delimitados na ficha, contrato host pinado.
- behavior: ZIP 16480050762 SHA-256 conferido; javap target 1.7.6, procedures e consumidores delimitados na ficha, contrato host pinado.
- parameters: ZIP 16480050762 SHA-256 conferido; javap target 1.7.6, procedures e consumidores delimitados na ficha, contrato host pinado.
- targeting: ZIP 16480050762 SHA-256 conferido; javap target 1.7.6, procedures e consumidores delimitados na ficha, contrato host pinado.
- costs: ZIP 16480050762 SHA-256 conferido; javap target 1.7.6, procedures e consumidores delimitados na ficha, contrato host pinado.
- integration: ZIP 16480050762 SHA-256 conferido; javap target 1.7.6, procedures e consumidores delimitados na ficha, contrato host pinado.
- validation: ZIP 16480050762 SHA-256 conferido; javap target 1.7.6, procedures e consumidores delimitados na ficha, contrato host pinado.

## invader-born-in-chaos-v1-door-knight.md

- identity: Score bloc e evento nativo comprovados, sem cancelamento de dano. Evidência estática e limites detalhados na ficha; JAR target SHA-256 verificado e dados do addon comparados.
- behavior: Score bloc e evento nativo comprovados, sem cancelamento de dano. Evidência estática e limites detalhados na ficha; JAR target SHA-256 verificado e dados do addon comparados.
- parameters: Score bloc e evento nativo comprovados, sem cancelamento de dano. Evidência estática e limites detalhados na ficha; JAR target SHA-256 verificado e dados do addon comparados.
- targeting: Score bloc e evento nativo comprovados, sem cancelamento de dano. Evidência estática e limites detalhados na ficha; JAR target SHA-256 verificado e dados do addon comparados.
- costs: Score bloc e evento nativo comprovados, sem cancelamento de dano. Evidência estática e limites detalhados na ficha; JAR target SHA-256 verificado e dados do addon comparados.
- integration: Score bloc e evento nativo comprovados, sem cancelamento de dano. Evidência estática e limites detalhados na ficha; JAR target SHA-256 verificado e dados do addon comparados.
- validation: Score bloc e evento nativo comprovados, sem cancelamento de dano. Evidência estática e limites detalhados na ficha; JAR target SHA-256 verificado e dados do addon comparados.

## invader-born-in-chaos-v1-dread-hound.md

- identity: JSON publisher, registry/builder e hashes target.
- behavior: Goals, melee, spawn e morte.
- parameters: Bases, reach literal, gamerule e iluminação.
- targeting: 20 classes adicionais, Player goal e DOGTRUCE no próprio mob.
- costs: Chance/tier/cooldown host; sem mana.
- integration: Trégua limitada ao goal e spawn natural separado do host.
- validation: ZIP SHA-exato, offsets e limites, NO_MUTATION.

## invader-born-in-chaos-v1-fallen-chaos-knight.md

- identity: JSON/JAR e registry, bases exatas.
- behavior: MeleeAttackGoal e procedures de morte/spawn.
- parameters: Atributos efetivos vs limite de distância fixo, xp e chances.
- targeting: Seletores e LoS, predicate natural separado.
- costs: Chance/tier host; gamerule de morte e sem mana.
- integration: MOB_SUMMONED sem cópia de marcas, Texture NBT.
- validation: Hashes JAR/ZIP, offsets e NO_MUTATION.

## invader-born-in-chaos-v1-krampus-henchman.md

- identity: JSON, registry/builder e JAR alvo 1.7.6.
- behavior: MeleeAttackGoal, hurt, baseTick e finalizeSpawn.
- parameters: Bases, alcance, resistência, contador appearance e predicado natural.
- targeting: Player, retaliação, LoS e alcance fixo.
- costs: Gates/tier/cooldown host; sem mana própria.
- integration: Atributos vanilla efetivos, efeitos de spawn não presumidos e persistentData.
- validation: ZIP SHA-exato, javap e offsets; NO_MUTATION.

## invader-born-in-chaos-v1-lifestealer.md

- identity: JSON/JAR publisher e registry, bases.
- behavior: MeleeAttackGoal e procedures exatas, transformação e alteração de bloco.
- parameters: Atributos efetivos, distância fixa, filtros de dano, comparação HP/maxHP.
- targeting: Seletores/LoS e predicado natural separado.
- costs: Chance/tier/cooldown host, gamerule natural, sem mana.
- integration: MOB_SUMMONED sem cópia de marcas, discard e DARK_ICE, Texture NBT.
- validation: Hashes JAR/ZIP, offsets e NO_MUTATION.

## invader-born-in-chaos-v1-missionary.md

- identity: Identidade JSON, release SHA-1, JAR alvo SHA-256, registry e builder explícitos.
- behavior: Ativação, IA, consumidor e efeitos nativos delimitados por offsets.
- parameters: Parâmetros exatos, valores base, tempo, efeitos e operações dos atributos.
- targeting: Filtros, alcance, gates de invader e predicados do target documentados.
- costs: Cooldown/gear/loot do host, sem mana ou recurso próprio.
- integration: Ownership dos produtores e consumidores, fronteiras de autoridade e NO_MUTATION.
- validation: ZIP 16484463465 com SHA-256 recalculado e evidências anteriores da mesma versão.

## invader-born-in-chaos-v1-mother-spider.md

- identity: Identidade JSON, release SHA-1, JAR alvo SHA-256, registry e builder explícitos.
- behavior: Ativação, IA, consumidor e efeitos nativos delimitados por offsets.
- parameters: Parâmetros exatos, valores base, tempo, efeitos e operações dos atributos.
- targeting: Filtros, alcance, gates de invader e predicados do target documentados.
- costs: Cooldown/gear/loot do host, sem mana ou recurso próprio.
- integration: Ownership dos produtores e consumidores, fronteiras de autoridade e NO_MUTATION.
- validation: ZIP 16484463465 com SHA-256 recalculado e evidências anteriores da mesma versão.

## invader-born-in-chaos-v1-pumpkin-spirit.md

- identity: JSON/JAR, registry e bases.
- behavior: MeleeAttackGoal, interação, persistência e transformação.
- parameters: Atributos efetivos, distância fixa, cura HEAL amp 0 duração 20, cooldown 20.
- targeting: Monster/retaliação, LoS, Player interagente.
- costs: Chance/tier/cooldown host e shrink 1 HAY_BLOCK.
- integration: MOB_SUMMONED sem cópia de marcas, discard, NBT Texture e Animal.
- validation: Hashes JAR/ZIP, offsets e NO_MUTATION.

## invader-born-in-chaos-v1-skeleton-thrasher.md

- identity: Score blocc e evento nativo comprovados, sem cancelamento de dano. Evidência estática e limites detalhados na ficha; JAR target SHA-256 verificado e dados do addon comparados.
- behavior: Score blocc e evento nativo comprovados, sem cancelamento de dano. Evidência estática e limites detalhados na ficha; JAR target SHA-256 verificado e dados do addon comparados.
- parameters: Score blocc e evento nativo comprovados, sem cancelamento de dano. Evidência estática e limites detalhados na ficha; JAR target SHA-256 verificado e dados do addon comparados.
- targeting: Score blocc e evento nativo comprovados, sem cancelamento de dano. Evidência estática e limites detalhados na ficha; JAR target SHA-256 verificado e dados do addon comparados.
- costs: Score blocc e evento nativo comprovados, sem cancelamento de dano. Evidência estática e limites detalhados na ficha; JAR target SHA-256 verificado e dados do addon comparados.
- integration: Score blocc e evento nativo comprovados, sem cancelamento de dano. Evidência estática e limites detalhados na ficha; JAR target SHA-256 verificado e dados do addon comparados.
- validation: Score blocc e evento nativo comprovados, sem cancelamento de dano. Evidência estática e limites detalhados na ficha; JAR target SHA-256 verificado e dados do addon comparados.

## invader-born-in-chaos-v1-supreme-bonescaller.md

- identity: ZIP 16480050762 SHA-256 conferido; javap 1.7.6, ranged, projectile, procedures, gates e consumidores documentados na ficha.
- behavior: ZIP 16480050762 SHA-256 conferido; javap 1.7.6, ranged, projectile, procedures, gates e consumidores documentados na ficha.
- parameters: ZIP 16480050762 SHA-256 conferido; javap 1.7.6, ranged, projectile, procedures, gates e consumidores documentados na ficha.
- targeting: ZIP 16480050762 SHA-256 conferido; javap 1.7.6, ranged, projectile, procedures, gates e consumidores documentados na ficha.
- costs: ZIP 16480050762 SHA-256 conferido; javap 1.7.6, ranged, projectile, procedures, gates e consumidores documentados na ficha.
- integration: ZIP 16480050762 SHA-256 conferido; javap 1.7.6, ranged, projectile, procedures, gates e consumidores documentados na ficha.
- validation: ZIP 16480050762 SHA-256 conferido; javap 1.7.6, ranged, projectile, procedures, gates e consumidores documentados na ficha.

## invader-born-in-chaos-v1-zombie-bruiser.md

- identity: JSON/JAR e registry, bases exatas.
- behavior: MeleeAttackGoal e procedures de morte/spawn e combustão.
- parameters: Atributos efetivos vs limite de distância fixo, xp e chances.
- targeting: Seletores e LoS, predicate natural separado.
- costs: Chance/tier host; gamerule de morte e sem mana.
- integration: MOB_SUMMONED sem cópia de marcas, Texture NBT.
- validation: Hashes JAR/ZIP, offsets e NO_MUTATION.

## invader-born-in-chaos-v1-zombie-clown.md

- identity: Contrato causal individual: JSON pinado, builder, goals, reação pré-dano, registro e consumidores de efeitos, morte e spawn; ZIP 16472466648 SHA-256 e offsets. NO_MUTATION.
- behavior: Contrato causal individual: JSON pinado, builder, goals, reação pré-dano, registro e consumidores de efeitos, morte e spawn; ZIP 16472466648 SHA-256 e offsets. NO_MUTATION.
- parameters: Contrato causal individual: JSON pinado, builder, goals, reação pré-dano, registro e consumidores de efeitos, morte e spawn; ZIP 16472466648 SHA-256 e offsets. NO_MUTATION.
- targeting: Contrato causal individual: JSON pinado, builder, goals, reação pré-dano, registro e consumidores de efeitos, morte e spawn; ZIP 16472466648 SHA-256 e offsets. NO_MUTATION.
- costs: Contrato causal individual: JSON pinado, builder, goals, reação pré-dano, registro e consumidores de efeitos, morte e spawn; ZIP 16472466648 SHA-256 e offsets. NO_MUTATION.
- integration: Contrato causal individual: JSON pinado, builder, goals, reação pré-dano, registro e consumidores de efeitos, morte e spawn; ZIP 16472466648 SHA-256 e offsets. NO_MUTATION.
- validation: Contrato causal individual: JSON pinado, builder, goals, reação pré-dano, registro e consumidores de efeitos, morte e spawn; ZIP 16472466648 SHA-256 e offsets. NO_MUTATION.

## invader-born-in-chaos-v1-zombie-lumberjack.md

- identity: Registry, builder, JSON publisher e JAR exato.
- behavior: Melee, RestrictSun, sol, morte, predicado natural.
- parameters: Atributos, alcance literal, duração fogo, chuva e chance MAGGOT.
- targeting: Melee e LoS, Player goal e tags naturais.
- costs: Chance/tier/cooldown host; sem mana.
- integration: Clima, morte, spawn separado e sem cópia de marks.
- validation: ZIPs SHA-exatos, procedures e callsites, NO_MUTATION.

## invader-cataclysm-amethyst-crab.md

- identity: ID, gate, JSON blob 0ef654dfcbdc530f3997c1799e6ce1316edc5e90, target amethyst_crab registrado Cataclysm 3.33, release pinado.
- behavior: Spawn host, registry/constraints, raridade, efeitos, atributos permanentes, gear e loot/NBT encadeados.
- parameters: Dados por raridade, pesos, steps, chance/amplifier, duração e encantamentos explícitos; variantes condicionadas quando presentes.
- targeting: Entidade Monster registrada, contexto jogador e filtro de dimensão/checagens host, sem targeting de cast.
- costs: Sem mana, charges ou custo próprio; cooldown spawn e tier pertencem ao host.
- integration: Autoridade Apotheosis/Placebo/Cataclysm, leitura de perfil e resultado, NO_MUTATION.
- validation: Source e JSONs, registry e classes target pinados, provas reproduzíveis; não QA/configuração/paridade binária.

## invader-cataclysm-berserker.md

- identity: ID, gate, JSON blob 363d7d6ff8e9e174fd2a5b0fcea8440a6d793c31, target ignited_berserker registrado Cataclysm 3.33, release pinado.
- behavior: Spawn host, registry/constraints, raridade, efeitos, atributos permanentes, gear e loot/NBT encadeados.
- parameters: Dados por raridade, pesos, steps, chance/amplifier, duração e encantamentos explícitos; variantes condicionadas quando presentes.
- targeting: Entidade Monster registrada, contexto jogador e filtro de dimensão/checagens host, sem targeting de cast.
- costs: Sem mana, charges ou custo próprio; cooldown spawn e tier pertencem ao host.
- integration: Autoridade Apotheosis/Placebo/Cataclysm, leitura de perfil e resultado, NO_MUTATION.
- validation: Source e JSONs, registry e classes target pinados, provas reproduzíveis; não QA/configuração/paridade binária.

## invader-cataclysm-coral-golem.md

- identity: ID, gate, JSON blob c79fc8faa94f2cfbd827c50bebbaea826c561681, target coral_golem registrado Cataclysm 3.33, release pinado.
- behavior: Spawn host, registry/constraints, raridade, efeitos, atributos permanentes, gear e loot/NBT encadeados.
- parameters: Dados por raridade, pesos, steps, chance/amplifier, duração e encantamentos explícitos; variantes condicionadas quando presentes.
- targeting: Entidade Monster registrada, contexto jogador e filtro de dimensão/checagens host, sem targeting de cast.
- costs: Sem mana, charges ou custo próprio; cooldown spawn e tier pertencem ao host.
- integration: Autoridade Apotheosis/Placebo/Cataclysm, leitura de perfil e resultado, NO_MUTATION.
- validation: Source e JSONs, registry e classes target pinados, provas reproduzíveis; não QA/configuração/paridade binária.

## invader-cataclysm-coralssus.md

- identity: ID, gate, JSON blob 2b020a525e5be078542a89a743106c87939b6ba3, target coralssus registrado Cataclysm 3.33, release pinado.
- behavior: Spawn host, registry/constraints, raridade, efeitos, atributos permanentes, gear e loot/NBT encadeados.
- parameters: Dados por raridade, pesos, steps, chance/amplifier, duração e encantamentos explícitos; variantes condicionadas quando presentes.
- targeting: Entidade Monster registrada, contexto jogador e filtro de dimensão/checagens host, sem targeting de cast.
- costs: Sem mana, charges ou custo próprio; cooldown spawn e tier pertencem ao host.
- integration: Autoridade Apotheosis/Placebo/Cataclysm, leitura de perfil e resultado, NO_MUTATION.
- validation: Source e JSONs, registry e classes target pinados, provas reproduzíveis; não QA/configuração/paridade binária.

## invader-cataclysm-deepling-angler.md

- identity: ID, gate, JSON blob 2daad508ed83cc11398e0c2a55c7ad092f9faf05, target deepling_angler registrado Cataclysm 3.33, release pinado.
- behavior: Spawn host, registry/constraints, raridade, efeitos, atributos permanentes, gear e loot/NBT encadeados.
- parameters: Dados por raridade, pesos, steps, chance/amplifier, duração e encantamentos explícitos; variantes condicionadas quando presentes.
- targeting: Entidade Monster registrada, contexto jogador e filtro de dimensão/checagens host, sem targeting de cast.
- costs: Sem mana, charges ou custo próprio; cooldown spawn e tier pertencem ao host.
- integration: Autoridade Apotheosis/Placebo/Cataclysm, leitura de perfil e resultado, NO_MUTATION.
- validation: Source e JSONs, registry e classes target pinados, provas reproduzíveis; não QA/configuração/paridade binária.

## invader-cataclysm-deepling-brute.md

- identity: ID, gate, JSON blob 67e9392e8d83314b6adca63335dccfdad9688153, target deepling_brute registrado Cataclysm 3.33, release pinado.
- behavior: Spawn host, registry/constraints, raridade, efeitos, atributos permanentes, gear e loot/NBT encadeados.
- parameters: Dados por raridade, pesos, steps, chance/amplifier, duração e encantamentos explícitos; variantes condicionadas quando presentes.
- targeting: Entidade Monster registrada, contexto jogador e filtro de dimensão/checagens host, sem targeting de cast.
- costs: Sem mana, charges ou custo próprio; cooldown spawn e tier pertencem ao host.
- integration: Autoridade Apotheosis/Placebo/Cataclysm, leitura de perfil e resultado, NO_MUTATION.
- validation: Source e JSONs, registry e classes target pinados, provas reproduzíveis; não QA/configuração/paridade binária.

## invader-cataclysm-deepling-priest.md

- identity: ID, gate, JSON blob 052634bb64a95009fe2b7030278491133c987613, target deepling_priest registrado Cataclysm 3.33, release pinado.
- behavior: Spawn host, registry/constraints, raridade, efeitos, atributos permanentes, gear e loot/NBT encadeados.
- parameters: Dados por raridade, pesos, steps, chance/amplifier, duração e encantamentos explícitos; variantes condicionadas quando presentes.
- targeting: Entidade Monster registrada, contexto jogador e filtro de dimensão/checagens host, sem targeting de cast.
- costs: Sem mana, charges ou custo próprio; cooldown spawn e tier pertencem ao host.
- integration: Autoridade Apotheosis/Placebo/Cataclysm, leitura de perfil e resultado, NO_MUTATION.
- validation: Source e JSONs, registry e classes target pinados, provas reproduzíveis; não QA/configuração/paridade binária.

## invader-cataclysm-deepling-warlock.md

- identity: ID, gate, JSON blob 3d2fc713266c183b740492bca0c58c572cfafa1a, target deepling_warlock registrado Cataclysm 3.33, release pinado.
- behavior: Spawn host, registry/constraints, raridade, efeitos, atributos permanentes, gear e loot/NBT encadeados.
- parameters: Dados por raridade, pesos, steps, chance/amplifier, duração e encantamentos explícitos; variantes condicionadas quando presentes.
- targeting: Entidade Monster registrada, contexto jogador e filtro de dimensão/checagens host, sem targeting de cast.
- costs: Sem mana, charges ou custo próprio; cooldown spawn e tier pertencem ao host.
- integration: Autoridade Apotheosis/Placebo/Cataclysm, leitura de perfil e resultado, NO_MUTATION.
- validation: Source e JSONs, registry e classes target pinados, provas reproduzíveis; não QA/configuração/paridade binária.

## invader-cataclysm-deepling.md

- identity: ID, gate, JSON blob 34c95e9f3c7fd0396f2a7fa8e638d7d93535dacf, target deepling registrado Cataclysm 3.33, release pinado.
- behavior: Spawn host, registry/constraints, raridade, efeitos, atributos permanentes, gear e loot/NBT encadeados.
- parameters: Dados por raridade, pesos, steps, chance/amplifier, duração e encantamentos explícitos; variantes condicionadas quando presentes.
- targeting: Entidade Monster registrada, contexto jogador e filtro de dimensão/checagens host, sem targeting de cast.
- costs: Sem mana, charges ou custo próprio; cooldown spawn e tier pertencem ao host.
- integration: Autoridade Apotheosis/Placebo/Cataclysm, leitura de perfil e resultado, NO_MUTATION.
- validation: Source e JSONs, registry e classes target pinados, provas reproduzíveis; não QA/configuração/paridade binária.

## invader-cataclysm-draugr.md

- identity: ID, gate, JSON blob c88b2b160dc5232603405ef43a34fc2620c2a9f5, target draugr registrado Cataclysm 3.33, release pinado.
- behavior: Spawn host, registry/constraints, raridade, efeitos, atributos permanentes, gear e loot/NBT encadeados.
- parameters: Dados por raridade, pesos, steps, chance/amplifier, duração e encantamentos explícitos; variantes condicionadas quando presentes.
- targeting: Entidade Monster registrada, contexto jogador e filtro de dimensão/checagens host, sem targeting de cast.
- costs: Sem mana, charges ou custo próprio; cooldown spawn e tier pertencem ao host.
- integration: Autoridade Apotheosis/Placebo/Cataclysm, leitura de perfil e resultado, NO_MUTATION.
- validation: Source e JSONs, registry e classes target pinados, provas reproduzíveis; não QA/configuração/paridade binária.

## invader-cataclysm-elite-draugr.md

- identity: ID, gate, JSON blob 6920b031d6e0346432dfe2041a8c27d03648a103, target elite_draugr registrado Cataclysm 3.33, release pinado.
- behavior: Spawn host, registry/constraints, raridade, efeitos, atributos permanentes, gear e loot/NBT encadeados.
- parameters: Dados por raridade, pesos, steps, chance/amplifier, duração e encantamentos explícitos; variantes condicionadas quando presentes.
- targeting: Entidade Monster registrada, contexto jogador e filtro de dimensão/checagens host, sem targeting de cast.
- costs: Sem mana, charges ou custo próprio; cooldown spawn e tier pertencem ao host.
- integration: Autoridade Apotheosis/Placebo/Cataclysm, leitura de perfil e resultado, NO_MUTATION.
- validation: Source e JSONs, registry e classes target pinados, provas reproduzíveis; não QA/configuração/paridade binária.

## invader-cataclysm-ender-golem.md

- identity: ID, gate, JSON blob 3052c27e61477383263b7ba1fcc25beb42fbafe7, target ender_golem registrado Cataclysm 3.33, release pinado.
- behavior: Spawn host, registry/constraints, raridade, efeitos, atributos permanentes, gear e loot/NBT encadeados.
- parameters: Dados por raridade, pesos, steps, chance/amplifier, duração e encantamentos explícitos; variantes condicionadas quando presentes.
- targeting: Entidade Monster registrada, contexto jogador e filtro de dimensão/checagens host, sem targeting de cast.
- costs: Sem mana, charges ou custo próprio; cooldown spawn e tier pertencem ao host.
- integration: Autoridade Apotheosis/Placebo/Cataclysm, leitura de perfil e resultado, NO_MUTATION.
- validation: Source e JSONs, registry e classes target pinados, provas reproduzíveis; não QA/configuração/paridade binária.

## invader-cataclysm-endermaptera.md

- identity: ID, gate, JSON blob c9129d712e701e75ffe92ea7c21c63b70db20b07, target endermaptera registrado Cataclysm 3.33, release pinado.
- behavior: Spawn host, registry/constraints, raridade, efeitos, atributos permanentes, gear e loot/NBT encadeados.
- parameters: Dados por raridade, pesos, steps, chance/amplifier, duração e encantamentos explícitos; variantes condicionadas quando presentes.
- targeting: Entidade Monster registrada, contexto jogador e filtro de dimensão/checagens host, sem targeting de cast.
- costs: Sem mana, charges ou custo próprio; cooldown spawn e tier pertencem ao host.
- integration: Autoridade Apotheosis/Placebo/Cataclysm, leitura de perfil e resultado, NO_MUTATION.
- validation: Source e JSONs, registry e classes target pinados, provas reproduzíveis; não QA/configuração/paridade binária.

## invader-cataclysm-koboleton.md

- identity: ID, gate, JSON blob e685c48d86994d8057417815487b49da5fd03dd9, target koboleton registrado Cataclysm 3.33, release pinado.
- behavior: Spawn host, registry/constraints, raridade, efeitos, atributos permanentes, gear e loot/NBT encadeados.
- parameters: Dados por raridade, pesos, steps, chance/amplifier, duração e encantamentos explícitos; variantes condicionadas quando presentes.
- targeting: Entidade Monster registrada, contexto jogador e filtro de dimensão/checagens host, sem targeting de cast.
- costs: Sem mana, charges ou custo próprio; cooldown spawn e tier pertencem ao host.
- integration: Autoridade Apotheosis/Placebo/Cataclysm, leitura de perfil e resultado, NO_MUTATION.
- validation: Source e JSONs, registry e classes target pinados, provas reproduzíveis; não QA/configuração/paridade binária.

## invader-cataclysm-ministrosity.md

- identity: JSON, target CREATURE, registro Cataclysm e versões pinados.
- behavior: Spawn original, initBoss, comportamento de pet e ciclo stock de balde delimitados.
- parameters: Pesos, raridade, efeitos, atributos, gear e bases documentados.
- targeting: Monster original, Mob alvo, dimensão e gates de domesticação.
- costs: Sem cast próprio; custos/estado nativos do spawn e pet.
- integration: Autoridade host/Cataclysm/NeoForge, fronteira NeoForgeData, NO_MUTATION.
- validation: Blobs fixados, espelho MC 1.21.1 e patches; sem QA/paridade.

## invader-cataclysm-modern-remnant.md

- identity: JSON, target CREATURE, registro Cataclysm e versões pinados.
- behavior: Spawn original, initBoss, comportamento de pet e ciclo stock de balde delimitados.
- parameters: Pesos, raridade, efeitos, atributos, gear e bases documentados.
- targeting: Monster original, Mob alvo, dimensão e gates de domesticação.
- costs: Sem cast próprio; custos/estado nativos do spawn e pet.
- integration: Autoridade host/Cataclysm/NeoForge, fronteira NeoForgeData, NO_MUTATION.
- validation: Blobs fixados, espelho MC 1.21.1 e patches; sem QA/paridade.

## invader-cataclysm-prowler.md

- identity: ID, gate, JSON blob 724a6d48337b7ce367f4c55896a8e81d9d66131e, target the_prowler registrado Cataclysm 3.33, release pinado.
- behavior: Spawn host, registry/constraints, raridade, efeitos, atributos permanentes, gear e loot/NBT encadeados.
- parameters: Dados por raridade, pesos, steps, chance/amplifier, duração e encantamentos explícitos; variantes condicionadas quando presentes.
- targeting: Entidade Monster registrada, contexto jogador e filtro de dimensão/checagens host, sem targeting de cast.
- costs: Sem mana, charges ou custo próprio; cooldown spawn e tier pertencem ao host.
- integration: Autoridade Apotheosis/Placebo/Cataclysm, leitura de perfil e resultado, NO_MUTATION.
- validation: Source e JSONs, registry e classes target pinados, provas reproduzíveis; não QA/configuração/paridade binária.

## invader-cataclysm-revenant.md

- identity: ID, gate, JSON blob 6b4f8c82819f8dbb0a4b9e96f73f277f968e4f79, target ignited_revenant registrado Cataclysm 3.33, release pinado.
- behavior: Spawn host, registry/constraints, raridade, efeitos, atributos permanentes, gear e loot/NBT encadeados.
- parameters: Dados por raridade, pesos, steps, chance/amplifier, duração e encantamentos explícitos; variantes condicionadas quando presentes.
- targeting: Entidade Monster registrada, contexto jogador e filtro de dimensão/checagens host, sem targeting de cast.
- costs: Sem mana, charges ou custo próprio; cooldown spawn e tier pertencem ao host.
- integration: Autoridade Apotheosis/Placebo/Cataclysm, leitura de perfil e resultado, NO_MUTATION.
- validation: Source e JSONs, registry e classes target pinados, provas reproduzíveis; não QA/configuração/paridade binária.

## invader-cataclysm-royal-draugr.md

- identity: ID, gate, JSON blob 611e62ebca789fc574f1d13b96cdb5676f15cf69, target royal_draugr registrado Cataclysm 3.33, release pinado.
- behavior: Spawn host, registry/constraints, raridade, efeitos, atributos permanentes, gear e loot/NBT encadeados.
- parameters: Dados por raridade, pesos, steps, chance/amplifier, duração e encantamentos explícitos; variantes condicionadas quando presentes.
- targeting: Entidade Monster registrada, contexto jogador e filtro de dimensão/checagens host, sem targeting de cast.
- costs: Sem mana, charges ou custo próprio; cooldown spawn e tier pertencem ao host.
- integration: Autoridade Apotheosis/Placebo/Cataclysm, leitura de perfil e resultado, NO_MUTATION.
- validation: Source e JSONs, registry e classes target pinados, provas reproduzíveis; não QA/configuração/paridade binária.

## invader-cataclysm-watcher.md

- identity: ID, gate, JSON blob ca6145a557157ae61cd5a6b1f62a63fb29eebc66, target the_watcher registrado Cataclysm 3.33, release pinado.
- behavior: Spawn host, registry/constraints, raridade, efeitos, atributos permanentes, gear e loot/NBT encadeados.
- parameters: Dados por raridade, pesos, steps, chance/amplifier, duração e encantamentos explícitos; variantes condicionadas quando presentes.
- targeting: Entidade Monster registrada, contexto jogador e filtro de dimensão/checagens host, sem targeting de cast.
- costs: Sem mana, charges ou custo próprio; cooldown spawn e tier pertencem ao host.
- integration: Autoridade Apotheosis/Placebo/Cataclysm, leitura de perfil e resultado, NO_MUTATION.
- validation: Source e JSONs, registry e classes target pinados, provas reproduzíveis; não QA/configuração/paridade binária.

## invader-deeperdarker-shattered.md

- identity: IDs e blobs 7414ce1554ddc202b4750829ac3aedfd5c320899/df0a40ece5929afdc974faecdd2d920091d142c5, codec/gates e registry target 1.4.1 pinados.
- behavior: Spawn host, registry/constraints, raridade, efeitos, atributos, gear e loot/NBT encadeados.
- parameters: Stats regulares e Ancient por raridade, pesos, steps, efeitos, chances/níveis de encantamento e regras de dimensão.
- targeting: Entidade Monster registrada em Otherside, contexto jogador e filtros/checagens host; sem targeting de cast.
- costs: Sem mana, charges ou custo de ação próprio; cooldown de spawn e tier são host.
- integration: Autoridade Apotheosis/Placebo/Deeper and Darker, observação read-only, NO_MUTATION.
- validation: JSONs e blobs do host, target, dimensão e registry confrontados; sem QA/config/paridade binária.

## invader-deeperdarker-shriek-worm.md

- identity: IDs e blobs 2045c8ee84fff76a33b00350d459005fe8bb33fe/919eef984f8fdda2590ffedbc06eb6c54cac9a99, codec/gates e registry target 1.4.1 pinados.
- behavior: Spawn host, registry/constraints, raridade, efeitos, atributos, gear e loot/NBT encadeados.
- parameters: Stats regulares e Ancient por raridade, pesos, steps, efeitos, chances/níveis de encantamento e regras de dimensão.
- targeting: Entidade Monster registrada em Otherside, contexto jogador e filtros/checagens host; sem targeting de cast.
- costs: Sem mana, charges ou custo de ação próprio; cooldown de spawn e tier são host.
- integration: Autoridade Apotheosis/Placebo/Deeper and Darker, observação read-only, NO_MUTATION.
- validation: JSONs e blobs do host, target, dimensão e registry confrontados; sem QA/config/paridade binária.

## invader-deeperdarker-stalker.md

- identity: IDs e blobs c85077a50de1ac200b7801a2d5df61389022a171/4a8921b89fe475c4be0b8d8f5231eeb3bd6f2b67, codec/gates e registry target 1.4.1 pinados.
- behavior: Spawn host, registry/constraints, raridade, efeitos, atributos, gear e loot/NBT encadeados.
- parameters: Stats regulares e Ancient por raridade, pesos, steps, efeitos, chances/níveis de encantamento e regras de dimensão.
- targeting: Entidade Monster registrada em Otherside, contexto jogador e filtros/checagens host; sem targeting de cast.
- costs: Sem mana, charges ou custo de ação próprio; cooldown de spawn e tier são host.
- integration: Autoridade Apotheosis/Placebo/Deeper and Darker, observação read-only, NO_MUTATION.
- validation: JSONs e blobs do host, target, dimensão e registry confrontados; sem QA/config/paridade binária.

## invader-mowziesmobs-naga.md

- identity: JSON exato, release, modlist e registry de target pinados.
- behavior: Host createBoss/initBoss e consumidor de target demonstrados, inclusive limites negativos.
- parameters: Stats por raridade, operações/StepFunction, atributos base e fórmulas do consumidor.
- targeting: Gates Monster original, dimensão, seleção, AABB, filtros do target.
- costs: Cooldown de grupo, chance/tier, gear/loot host; sem mana/cast próprio.
- integration: Autoridade host e target, estados, NBT e NO_MUTATION.
- validation: JSON e classes com commits/blobs reproduzíveis; SHA-1 declarado; sem paridade binária ou QA.

## invader-mowziesmobs-umvuthana-crane.md

- identity: JSON exato, release, modlist e registry de target pinados.
- behavior: Host createBoss/initBoss e consumidor de target demonstrados, inclusive limites negativos.
- parameters: Stats por raridade, operações/StepFunction, atributos base e fórmulas do consumidor.
- targeting: Gates Monster original, dimensão, seleção, AABB, filtros do target.
- costs: Cooldown de grupo, chance/tier, gear/loot host; sem mana/cast próprio.
- integration: Autoridade host e target, estados, NBT e NO_MUTATION.
- validation: JSON e classes com commits/blobs reproduzíveis; SHA-1 declarado; sem paridade binária ou QA.

## invader-mowziesmobs-umvuthana-raptor.md

- identity: JSON exato, release, modlist e registry de target pinados.
- behavior: Host createBoss/initBoss e consumidor de target demonstrados, inclusive limites negativos.
- parameters: Stats por raridade, operações/StepFunction, atributos base e fórmulas do consumidor.
- targeting: Gates Monster original, dimensão, seleção, AABB, filtros do target.
- costs: Cooldown de grupo, chance/tier, gear/loot host; sem mana/cast próprio.
- integration: Autoridade host e target, estados, NBT e NO_MUTATION.
- validation: JSON e classes com commits/blobs reproduzíveis; SHA-1 declarado; sem paridade binária ou QA.

## invader-mowziesmobs-umvuthana.md

- identity: JSON exato, release, modlist e registry de target pinados.
- behavior: Host createBoss/initBoss e consumidor de target demonstrados, inclusive limites negativos.
- parameters: Stats por raridade, operações/StepFunction, atributos base e fórmulas do consumidor.
- targeting: Gates Monster original, dimensão, seleção, AABB, filtros do target.
- costs: Cooldown de grupo, chance/tier, gear/loot host; sem mana/cast próprio.
- integration: Autoridade host e target, estados, NBT e NO_MUTATION.
- validation: JSON e classes com commits/blobs reproduzíveis; SHA-1 declarado; sem paridade binária ou QA.

## invader-spawn-rule-deeperdarker.md

- identity: Chave deeperdarker:otherside, blob 2cd81936ac4f3f316c7680c397beaa969c04c62e, target 1.4.1.
- behavior: Evento, seleção, spawn, cancelamento e cooldown host.
- parameters: Cinco chances, comparação inclusiva, codec e defaults.
- targeting: Monster, tipo spawn, player, dimensão, superfície e constraints.
- costs: Cooldown host; N/A mana/cast/charges próprios.
- integration: Attachment e autoridade host, NO_MUTATION.
- validation: JSON, consumidores e registry alvo pinados; sem QA/paridade.

## loot-category-exclusion.md

- identity: Map ITEM, dois seletores, JSON e registro Potion Charm.
- behavior: LootCategory.forItem, LootController e AffixLootRegistry.
- parameters: NONE e replace true; sem chance.
- targeting: Item registrado e tag com membros externos não presumidos.
- costs: N/A mana/cast/cooldown/custo próprio.
- integration: Autoridade host e map synced, NO_MUTATION.
- validation: JSON e source host pinados, limites tag/config/QA.

## loot-entry-apothic-compats-ars-nouveau-arcanist-boots.md

- identity: JSON 2e96599c423dada95d8af4dc68011e962d8303c8; registro e item ars_nouveau:arcanist_boots no target 5.14.0 pinado.
- behavior: Gate, AffixLootRegistry, Constraints, sorteio e LootController demonstrados em fonte host.
- parameters: Stack, pesos por tier, quality, rarities e dimensão exatos no JSON; defaults e fórmula documentados.
- targeting: Slot stock boots; contexto de geração e precedência de data map delimitados.
- costs: N/A cast, mana, cooldown, charges próprios; entrada de loot não é ação do item.
- integration: Autoridade do host sobre seleção e afixos; target sobre item; pontos observáveis sem mutação.
- validation: Blob JSON reproduzido, revisões exatas host/target e registro/tipo comprovados; sem QA ou paridade física.

## loot-entry-apothic-compats-ars-nouveau-arcanist-hood.md

- identity: JSON efafed671b77d588223fb5dcca3d961cbe48c08a; registro e item ars_nouveau:arcanist_hood no target 5.14.0 pinado.
- behavior: Gate, AffixLootRegistry, Constraints, sorteio e LootController demonstrados em fonte host.
- parameters: Stack, pesos por tier, quality, rarities e dimensão exatos no JSON; defaults e fórmula documentados.
- targeting: Slot stock helmet; contexto de geração e precedência de data map delimitados.
- costs: N/A cast, mana, cooldown, charges próprios; entrada de loot não é ação do item.
- integration: Autoridade do host sobre seleção e afixos; target sobre item; pontos observáveis sem mutação.
- validation: Blob JSON reproduzido, revisões exatas host/target e registro/tipo comprovados; sem QA ou paridade física.

## loot-entry-apothic-compats-ars-nouveau-arcanist-leggings.md

- identity: JSON baaa16b18509831812cec3b492592b20ef6ac3a6; registro e item ars_nouveau:arcanist_leggings no target 5.14.0 pinado.
- behavior: Gate, AffixLootRegistry, Constraints, sorteio e LootController demonstrados em fonte host.
- parameters: Stack, pesos por tier, quality, rarities e dimensão exatos no JSON; defaults e fórmula documentados.
- targeting: Slot stock leggings; contexto de geração e precedência de data map delimitados.
- costs: N/A cast, mana, cooldown, charges próprios; entrada de loot não é ação do item.
- integration: Autoridade do host sobre seleção e afixos; target sobre item; pontos observáveis sem mutação.
- validation: Blob JSON reproduzido, revisões exatas host/target e registro/tipo comprovados; sem QA ou paridade física.

## loot-entry-apothic-compats-ars-nouveau-arcanist-robes.md

- identity: JSON 8cc241921fa4c95d9e195f9cfad7ae006864dbe2; registro e item ars_nouveau:arcanist_robes no target 5.14.0 pinado.
- behavior: Gate, AffixLootRegistry, Constraints, sorteio e LootController demonstrados em fonte host.
- parameters: Stack, pesos por tier, quality, rarities e dimensão exatos no JSON; defaults e fórmula documentados.
- targeting: Slot stock chestplate; contexto de geração e precedência de data map delimitados.
- costs: N/A cast, mana, cooldown, charges próprios; entrada de loot não é ação do item.
- integration: Autoridade do host sobre seleção e afixos; target sobre item; pontos observáveis sem mutação.
- validation: Blob JSON reproduzido, revisões exatas host/target e registro/tipo comprovados; sem QA ou paridade física.

## loot-entry-apothic-compats-ars-nouveau-battlemage-boots.md

- identity: JSON 660b568d3663ef401476895495f808dfb2a1f391; registro e item ars_nouveau:battlemage_boots no target 5.14.0 pinado.
- behavior: Gate, AffixLootRegistry, Constraints, sorteio e LootController demonstrados em fonte host.
- parameters: Stack, pesos por tier, quality, rarities e dimensão exatos no JSON; defaults e fórmula documentados.
- targeting: Slot stock boots; contexto de geração e precedência de data map delimitados.
- costs: N/A cast, mana, cooldown, charges próprios; entrada de loot não é ação do item.
- integration: Autoridade do host sobre seleção e afixos; target sobre item; pontos observáveis sem mutação.
- validation: Blob JSON reproduzido, revisões exatas host/target e registro/tipo comprovados; sem QA ou paridade física.

## loot-entry-apothic-compats-ars-nouveau-battlemage-hood.md

- identity: JSON d34fe5a8c48e0128ec529f1623601b78856f9f2e; registro e item ars_nouveau:battlemage_hood no target 5.14.0 pinado.
- behavior: Gate, AffixLootRegistry, Constraints, sorteio e LootController demonstrados em fonte host.
- parameters: Stack, pesos por tier, quality, rarities e dimensão exatos no JSON; defaults e fórmula documentados.
- targeting: Slot stock helmet; contexto de geração e precedência de data map delimitados.
- costs: N/A cast, mana, cooldown, charges próprios; entrada de loot não é ação do item.
- integration: Autoridade do host sobre seleção e afixos; target sobre item; pontos observáveis sem mutação.
- validation: Blob JSON reproduzido, revisões exatas host/target e registro/tipo comprovados; sem QA ou paridade física.

## loot-entry-apothic-compats-ars-nouveau-battlemage-leggings.md

- identity: JSON 4b4ae5a7f02a7a0a01d66b672a764e16d9990a4a; registro e item ars_nouveau:battlemage_leggings no target 5.14.0 pinado.
- behavior: Gate, AffixLootRegistry, Constraints, sorteio e LootController demonstrados em fonte host.
- parameters: Stack, pesos por tier, quality, rarities e dimensão exatos no JSON; defaults e fórmula documentados.
- targeting: Slot stock leggings; contexto de geração e precedência de data map delimitados.
- costs: N/A cast, mana, cooldown, charges próprios; entrada de loot não é ação do item.
- integration: Autoridade do host sobre seleção e afixos; target sobre item; pontos observáveis sem mutação.
- validation: Blob JSON reproduzido, revisões exatas host/target e registro/tipo comprovados; sem QA ou paridade física.

## loot-entry-apothic-compats-ars-nouveau-battlemage-robes.md

- identity: JSON db79457133f5efdf8b9601d5cef9872d8e4e063b; registro e item ars_nouveau:battlemage_robes no target 5.14.0 pinado.
- behavior: Gate, AffixLootRegistry, Constraints, sorteio e LootController demonstrados em fonte host.
- parameters: Stack, pesos por tier, quality, rarities e dimensão exatos no JSON; defaults e fórmula documentados.
- targeting: Slot stock chestplate; contexto de geração e precedência de data map delimitados.
- costs: N/A cast, mana, cooldown, charges próprios; entrada de loot não é ação do item.
- integration: Autoridade do host sobre seleção e afixos; target sobre item; pontos observáveis sem mutação.
- validation: Blob JSON reproduzido, revisões exatas host/target e registro/tipo comprovados; sem QA ou paridade física.

## loot-entry-apothic-compats-ars-nouveau-enchanters-shield.md

- identity: JSON e ID de registry target confrontados em fonte exata.
- behavior: Cadeia de seleção e geração host, predicado stock demonstrado.
- parameters: Stack, pesos, tier, rarity e constraints individuais documentados.
- targeting: Gate mod_loaded, contexto e categoria stock apotheosis:shield.
- costs: N/A cast, mana, cooldown e custo próprios.
- integration: Autoridade host, pontos observáveis, NO_MUTATION.
- validation: Blob JSON previamente conferido; target e NeoForge pinados, sem QA/paridade.

## loot-entry-apothic-compats-ars-nouveau-enchanters-sword.md

- identity: JSON e ID de registry target confrontados em fonte exata.
- behavior: Cadeia de seleção e geração host, predicado stock demonstrado.
- parameters: Stack, pesos, tier, rarity e constraints individuais documentados.
- targeting: Gate mod_loaded, contexto e categoria stock apotheosis:melee_weapon.
- costs: N/A cast, mana, cooldown e custo próprios.
- integration: Autoridade host, pontos observáveis, NO_MUTATION.
- validation: Blob JSON previamente conferido; target e NeoForge pinados, sem QA/paridade.

## loot-entry-apothic-compats-ars-nouveau-sorcerer-boots.md

- identity: JSON d77236183d606c4ae71558ff74e943a44da3b1bd; registro e item ars_nouveau:sorcerer_boots no target pinado.
- behavior: Gate, AffixLootRegistry, Constraints, sorteio e LootController demonstrados em fonte host.
- parameters: Stack, pesos por tier, quality, rarities e dimensão exatos no JSON; defaults e fórmula documentados.
- targeting: Slot stock boots; contexto de geração e precedência de data map delimitados.
- costs: N/A cast, mana, cooldown, charges próprios; entrada de loot não é ação do item.
- integration: Autoridade host sobre seleção e afixos; target sobre item; pontos observáveis sem mutação.
- validation: Blob JSON reproduzido, revisões exatas host/target e registro/tipo comprovados; sem QA ou paridade física.

## loot-entry-apothic-compats-ars-nouveau-sorcerer-hood.md

- identity: JSON e57231b490e56cc2b072496ad9ece5ef0ff7a62a; registro e item ars_nouveau:sorcerer_hood no target pinado.
- behavior: Gate, AffixLootRegistry, Constraints, sorteio e LootController demonstrados em fonte host.
- parameters: Stack, pesos por tier, quality, rarities e dimensão exatos no JSON; defaults e fórmula documentados.
- targeting: Slot stock helmet; contexto de geração e precedência de data map delimitados.
- costs: N/A cast, mana, cooldown, charges próprios; entrada de loot não é ação do item.
- integration: Autoridade host sobre seleção e afixos; target sobre item; pontos observáveis sem mutação.
- validation: Blob JSON reproduzido, revisões exatas host/target e registro/tipo comprovados; sem QA ou paridade física.

## loot-entry-apothic-compats-ars-nouveau-sorcerer-leggings.md

- identity: JSON abbe59b7833558dca3238e29f585fbaa021c2d89; registro e item ars_nouveau:sorcerer_leggings no target pinado.
- behavior: Gate, AffixLootRegistry, Constraints, sorteio e LootController demonstrados em fonte host.
- parameters: Stack, pesos por tier, quality, rarities e dimensão exatos no JSON; defaults e fórmula documentados.
- targeting: Slot stock leggings; contexto de geração e precedência de data map delimitados.
- costs: N/A cast, mana, cooldown, charges próprios; entrada de loot não é ação do item.
- integration: Autoridade host sobre seleção e afixos; target sobre item; pontos observáveis sem mutação.
- validation: Blob JSON reproduzido, revisões exatas host/target e registro/tipo comprovados; sem QA ou paridade física.

## loot-entry-apothic-compats-ars-nouveau-sorcerer-robes.md

- identity: JSON 9817ffcb5ae8d0db129f769f09511d797eed24f0; registro e item ars_nouveau:sorcerer_robes no target pinado.
- behavior: Gate, AffixLootRegistry, Constraints, sorteio e LootController demonstrados em fonte host.
- parameters: Stack, pesos por tier, quality, rarities e dimensão exatos no JSON; defaults e fórmula documentados.
- targeting: Slot stock chestplate; contexto de geração e precedência de data map delimitados.
- costs: N/A cast, mana, cooldown, charges próprios; entrada de loot não é ação do item.
- integration: Autoridade host sobre seleção e afixos; target sobre item; pontos observáveis sem mutação.
- validation: Blob JSON reproduzido, revisões exatas host/target e registro/tipo comprovados; sem QA ou paridade física.

## loot-entry-apothic-compats-cataclysm-black-steel-axe.md

- identity: JSON 6301f7762864cc1d3a3d500f4297e8d458c9c491, ID cataclysm:black_steel_axe, registro e tier na versão target pinada.
- behavior: Seleção, geração host e fallback MELEE_WEAPON causalmente comprovados em fonte.
- parameters: Stack, pesos, tier, rarity, constraints e cálculo stock do fallback documentados.
- targeting: Gate mod_loaded, contexto de loot e compute 1+6+2−3.1≈5.9 > 1.
- costs: Sem cast, mana, cooldown ou custo próprio da entrada de loot.
- integration: Autoridade host, parâmetros observáveis, sem duplicar geração; NO_MUTATION.
- validation: Source target/host/NeoForge fixados, espelho vanilla 1.21.1 com mapeamento cruzado; sem paridade binária ou QA.

## loot-entry-apothic-compats-cataclysm-black-steel-pickaxe.md

- identity: JSON e ID de registry target confrontados em source exato.
- behavior: Seleção e geração host; predicado categoria stock demonstrado.
- parameters: Stack, pesos, tier, rarity e constraints individuais documentados.
- targeting: Gate mod_loaded, contexto, PICKAXE_DIG e apotheosis:breaker.
- costs: N/A cast, mana, cooldown e custo próprios.
- integration: Autoridade host, pontos observáveis, NO_MUTATION.
- validation: Blob JSON previamente conferido; target e NeoForge pinados; sem QA/paridade.

## loot-entry-apothic-compats-cataclysm-black-steel-shovel.md

- identity: JSON e ID de registry target confrontados em source exato.
- behavior: Seleção e geração host; predicado categoria stock demonstrado.
- parameters: Stack, pesos, tier, rarity e constraints individuais documentados.
- targeting: Gate mod_loaded, contexto, SHOVEL_DIG e apotheosis:breaker.
- costs: N/A cast, mana, cooldown e custo próprios.
- integration: Autoridade host, pontos observáveis, NO_MUTATION.
- validation: Blob JSON previamente conferido; target e NeoForge pinados; sem QA/paridade.

## loot-entry-apothic-compats-cataclysm-black-steel-sword.md

- identity: JSON e ID de registry target confrontados em source exato.
- behavior: Seleção e geração host; predicado categoria stock demonstrado.
- parameters: Stack, pesos, tier, rarity e constraints individuais documentados.
- targeting: Gate mod_loaded, contexto, SWORD_DIG e apotheosis:melee_weapon.
- costs: N/A cast, mana, cooldown e custo próprios.
- integration: Autoridade host, pontos observáveis, NO_MUTATION.
- validation: Blob JSON previamente conferido; target e NeoForge pinados; sem QA/paridade.

## loot-entry-apothic-compats-deeperdarker-resonarium-axe.md

- identity: JSON 716a76f89a5f6c31afe47f680357ab29a579b12a, ID deeperdarker:resonarium_axe, registro e tier na versão target pinada.
- behavior: Seleção, geração host e fallback MELEE_WEAPON causalmente comprovados em fonte.
- parameters: Stack, pesos, tier, rarity, constraints e cálculo stock do fallback documentados.
- targeting: Gate mod_loaded, contexto de loot e compute 1+5+3−3=6 > 1.
- costs: Sem cast, mana, cooldown ou custo próprio da entrada de loot.
- integration: Autoridade host, parâmetros observáveis, sem duplicar geração; NO_MUTATION.
- validation: Source target/host/NeoForge fixados, espelho vanilla 1.21.1 com mapeamento cruzado; sem paridade binária ou QA.

## loot-entry-apothic-compats-deeperdarker-resonarium-boots.md

- identity: JSON 08d725ea64c609f52a79538ec63f592b7525111e; registro e item deeperdarker:resonarium_boots no target pinado.
- behavior: Gate, AffixLootRegistry, Constraints, sorteio e LootController demonstrados em fonte host.
- parameters: Stack, pesos por tier, quality, rarities e dimensão exatos no JSON; defaults e fórmula documentados.
- targeting: Slot stock boots; contexto de geração e precedência de data map delimitados.
- costs: N/A cast, mana, cooldown, charges próprios; entrada de loot não é ação do item.
- integration: Autoridade host sobre seleção e afixos; target sobre item; pontos observáveis sem mutação.
- validation: Blob JSON reproduzido, revisões exatas host/target e registro/tipo comprovados; sem QA ou paridade física.

## loot-entry-apothic-compats-deeperdarker-resonarium-chestplate.md

- identity: JSON 64ec0b311a70e19607a84f39238568218f5c719a; registro e item deeperdarker:resonarium_chestplate no target pinado.
- behavior: Gate, AffixLootRegistry, Constraints, sorteio e LootController demonstrados em fonte host.
- parameters: Stack, pesos por tier, quality, rarities e dimensão exatos no JSON; defaults e fórmula documentados.
- targeting: Slot stock chestplate; contexto de geração e precedência de data map delimitados.
- costs: N/A cast, mana, cooldown, charges próprios; entrada de loot não é ação do item.
- integration: Autoridade host sobre seleção e afixos; target sobre item; pontos observáveis sem mutação.
- validation: Blob JSON reproduzido, revisões exatas host/target e registro/tipo comprovados; sem QA ou paridade física.

## loot-entry-apothic-compats-deeperdarker-resonarium-helmet.md

- identity: JSON 94a7dc7a110b7a5b79b4cbbcfb5721697ccc329b; registro e item deeperdarker:resonarium_helmet no target pinado.
- behavior: Gate, AffixLootRegistry, Constraints, sorteio e LootController demonstrados em fonte host.
- parameters: Stack, pesos por tier, quality, rarities e dimensão exatos no JSON; defaults e fórmula documentados.
- targeting: Slot stock helmet; contexto de geração e precedência de data map delimitados.
- costs: N/A cast, mana, cooldown, charges próprios; entrada de loot não é ação do item.
- integration: Autoridade host sobre seleção e afixos; target sobre item; pontos observáveis sem mutação.
- validation: Blob JSON reproduzido, revisões exatas host/target e registro/tipo comprovados; sem QA ou paridade física.

## loot-entry-apothic-compats-deeperdarker-resonarium-leggings.md

- identity: JSON 9d89a6e41b50df2012e9e188baa4849f06e0fde9; registro e item deeperdarker:resonarium_leggings no target pinado.
- behavior: Gate, AffixLootRegistry, Constraints, sorteio e LootController demonstrados em fonte host.
- parameters: Stack, pesos por tier, quality, rarities e dimensão exatos no JSON; defaults e fórmula documentados.
- targeting: Slot stock leggings; contexto de geração e precedência de data map delimitados.
- costs: N/A cast, mana, cooldown, charges próprios; entrada de loot não é ação do item.
- integration: Autoridade host sobre seleção e afixos; target sobre item; pontos observáveis sem mutação.
- validation: Blob JSON reproduzido, revisões exatas host/target e registro/tipo comprovados; sem QA ou paridade física.

## loot-entry-apothic-compats-deeperdarker-resonarium-pickaxe.md

- identity: JSON e ID de registry target confrontados em source exato.
- behavior: Seleção e geração host; predicado categoria stock demonstrado.
- parameters: Stack, pesos, tier, rarity e constraints individuais documentados.
- targeting: Gate mod_loaded, contexto, PICKAXE_DIG e apotheosis:breaker.
- costs: N/A cast, mana, cooldown e custo próprios.
- integration: Autoridade host, pontos observáveis, NO_MUTATION.
- validation: Blob JSON previamente conferido; target e NeoForge pinados; sem QA/paridade.

## loot-entry-apothic-compats-deeperdarker-resonarium-shovel.md

- identity: JSON e ID de registry target confrontados em source exato.
- behavior: Seleção e geração host; predicado categoria stock demonstrado.
- parameters: Stack, pesos, tier, rarity e constraints individuais documentados.
- targeting: Gate mod_loaded, contexto, SHOVEL_DIG e apotheosis:breaker.
- costs: N/A cast, mana, cooldown e custo próprios.
- integration: Autoridade host, pontos observáveis, NO_MUTATION.
- validation: Blob JSON previamente conferido; target e NeoForge pinados; sem QA/paridade.

## loot-entry-apothic-compats-deeperdarker-resonarium-sword.md

- identity: JSON e ID de registry target confrontados em source exato.
- behavior: Seleção e geração host; predicado categoria stock demonstrado.
- parameters: Stack, pesos, tier, rarity e constraints individuais documentados.
- targeting: Gate mod_loaded, contexto, SWORD_DIG e apotheosis:melee_weapon.
- costs: N/A cast, mana, cooldown e custo próprios.
- integration: Autoridade host, pontos observáveis, NO_MUTATION.
- validation: Blob JSON previamente conferido; target e NeoForge pinados; sem QA/paridade.

## loot-entry-apothic-compats-deeperdarker-warden-axe.md

- identity: JSON 4a4749b7ffbd315a31afa80cfa196caca5f5938f, ID deeperdarker:warden_axe, registro e tier na versão target pinada.
- behavior: Seleção, geração host e fallback MELEE_WEAPON causalmente comprovados em fonte.
- parameters: Stack, pesos, tier, rarity, constraints e cálculo stock do fallback documentados.
- targeting: Gate mod_loaded, contexto de loot e compute 1+5+5−3=8 > 1.
- costs: Sem cast, mana, cooldown ou custo próprio da entrada de loot.
- integration: Autoridade host, parâmetros observáveis, sem duplicar geração; NO_MUTATION.
- validation: Source target/host/NeoForge fixados, espelho vanilla 1.21.1 com mapeamento cruzado; sem paridade binária ou QA.

## loot-entry-apothic-compats-deeperdarker-warden-boots.md

- identity: JSON 7a49bc1fb7d88f619024d958ca85e8d570747444; registro e item deeperdarker:warden_boots no target 1.4.1 pinado.
- behavior: Gate, AffixLootRegistry, Constraints, sorteio e LootController demonstrados em fonte host.
- parameters: Stack, pesos por tier, quality, rarities e dimensão exatos no JSON; defaults e fórmula documentados.
- targeting: Slot stock boots; contexto de geração e precedência de data map delimitados.
- costs: N/A cast, mana, cooldown, charges próprios; entrada de loot não é ação do item.
- integration: Autoridade host sobre seleção e afixos; target sobre item; pontos observáveis sem mutação.
- validation: Blob JSON reproduzido, revisões exatas host/target e registro/tipo comprovados; sem QA ou paridade física.

## loot-entry-apothic-compats-deeperdarker-warden-chestplate.md

- identity: JSON 744a034144ada805d31027c5daaff2be3349a72f; registro e item deeperdarker:warden_chestplate no target 1.4.1 pinado.
- behavior: Gate, AffixLootRegistry, Constraints, sorteio e LootController demonstrados em fonte host.
- parameters: Stack, pesos por tier, quality, rarities e dimensão exatos no JSON; defaults e fórmula documentados.
- targeting: Slot stock chestplate; contexto de geração e precedência de data map delimitados.
- costs: N/A cast, mana, cooldown, charges próprios; entrada de loot não é ação do item.
- integration: Autoridade host sobre seleção e afixos; target sobre item; pontos observáveis sem mutação.
- validation: Blob JSON reproduzido, revisões exatas host/target e registro/tipo comprovados; sem QA ou paridade física.

## loot-entry-apothic-compats-deeperdarker-warden-helmet.md

- identity: JSON 05d62cd29f1d7edced4a6376f82906e0aa303e26; registro e item deeperdarker:warden_helmet no target 1.4.1 pinado.
- behavior: Gate, AffixLootRegistry, Constraints, sorteio e LootController demonstrados em fonte host.
- parameters: Stack, pesos por tier, quality, rarities e dimensão exatos no JSON; defaults e fórmula documentados.
- targeting: Slot stock helmet; contexto de geração e precedência de data map delimitados.
- costs: N/A cast, mana, cooldown, charges próprios; entrada de loot não é ação do item.
- integration: Autoridade host sobre seleção e afixos; target sobre item; pontos observáveis sem mutação.
- validation: Blob JSON reproduzido, revisões exatas host/target e registro/tipo comprovados; sem QA ou paridade física.

## loot-entry-apothic-compats-deeperdarker-warden-leggings.md

- identity: JSON 7bd29a8df42309965ebb9bfd213e6d9194246536; registro e item deeperdarker:warden_leggings no target 1.4.1 pinado.
- behavior: Gate, AffixLootRegistry, Constraints, sorteio e LootController demonstrados em fonte host.
- parameters: Stack, pesos por tier, quality, rarities e dimensão exatos no JSON; defaults e fórmula documentados.
- targeting: Slot stock leggings; contexto de geração e precedência de data map delimitados.
- costs: N/A cast, mana, cooldown, charges próprios; entrada de loot não é ação do item.
- integration: Autoridade host sobre seleção e afixos; target sobre item; pontos observáveis sem mutação.
- validation: Blob JSON reproduzido, revisões exatas host/target e registro/tipo comprovados; sem QA ou paridade física.

## loot-entry-apothic-compats-deeperdarker-warden-pickaxe.md

- identity: JSON e ID de registry target confrontados em source exato.
- behavior: Seleção e geração host; predicado categoria stock demonstrado.
- parameters: Stack, pesos, tier, rarity e constraints individuais documentados.
- targeting: Gate mod_loaded, contexto, PICKAXE_DIG e apotheosis:breaker.
- costs: N/A cast, mana, cooldown e custo próprios.
- integration: Autoridade host, pontos observáveis, NO_MUTATION.
- validation: Blob JSON previamente conferido; target e NeoForge pinados; sem QA/paridade.

## loot-entry-apothic-compats-deeperdarker-warden-shovel.md

- identity: JSON e ID de registry target confrontados em source exato.
- behavior: Seleção e geração host; predicado categoria stock demonstrado.
- parameters: Stack, pesos, tier, rarity e constraints individuais documentados.
- targeting: Gate mod_loaded, contexto, SHOVEL_DIG e apotheosis:breaker.
- costs: N/A cast, mana, cooldown e custo próprios.
- integration: Autoridade host, pontos observáveis, NO_MUTATION.
- validation: Blob JSON previamente conferido; target e NeoForge pinados; sem QA/paridade.

## loot-entry-apothic-compats-deeperdarker-warden-sword.md

- identity: JSON e ID de registry target confrontados em source exato.
- behavior: Seleção e geração host; predicado categoria stock demonstrado.
- parameters: Stack, pesos, tier, rarity e constraints individuais documentados.
- targeting: Gate mod_loaded, contexto, SWORD_DIG e apotheosis:melee_weapon.
- costs: N/A cast, mana, cooldown e custo próprios.
- integration: Autoridade host, pontos observáveis, NO_MUTATION.
- validation: Blob JSON previamente conferido; target e NeoForge pinados; sem QA/paridade.

## loot-entry-apothic-compats-farmersdelight-diamond-knife.md

- identity: JSON e ID de registry target confrontados em fonte exata.
- behavior: Cadeia de seleção e geração host, predicado stock demonstrado.
- parameters: Stack, pesos, tier, rarity e constraints individuais documentados.
- targeting: Gate mod_loaded, contexto e categoria stock apotheosis:melee_weapon.
- costs: N/A cast, mana, cooldown e custo próprios.
- integration: Autoridade host, pontos observáveis, NO_MUTATION.
- validation: Blob JSON previamente conferido; target e NeoForge pinados, sem QA/paridade.

## loot-entry-apothic-compats-farmersdelight-iron-knife.md

- identity: JSON e ID de registry target confrontados em fonte exata.
- behavior: Cadeia de seleção e geração host, predicado stock demonstrado.
- parameters: Stack, pesos, tier, rarity e constraints individuais documentados.
- targeting: Gate mod_loaded, contexto e categoria stock apotheosis:melee_weapon.
- costs: N/A cast, mana, cooldown e custo próprios.
- integration: Autoridade host, pontos observáveis, NO_MUTATION.
- validation: Blob JSON previamente conferido; target e NeoForge pinados, sem QA/paridade.

## loot-entry-apothic-compats-farmersdelight-nether-diamond-knife.md

- identity: JSON e ID de registry target confrontados em fonte exata.
- behavior: Cadeia de seleção e geração host, predicado stock demonstrado.
- parameters: Stack, pesos, tier, rarity e constraints individuais documentados.
- targeting: Gate mod_loaded, contexto e categoria stock apotheosis:melee_weapon.
- costs: N/A cast, mana, cooldown e custo próprios.
- integration: Autoridade host, pontos observáveis, NO_MUTATION.
- validation: Blob JSON previamente conferido; target e NeoForge pinados, sem QA/paridade.

## loot-entry-apothic-compats-farmersdelight-nether-netherite-knife.md

- identity: JSON e ID de registry target confrontados em fonte exata.
- behavior: Cadeia de seleção e geração host, predicado stock demonstrado.
- parameters: Stack, pesos, tier, rarity e constraints individuais documentados.
- targeting: Gate mod_loaded, contexto e categoria stock apotheosis:melee_weapon.
- costs: N/A cast, mana, cooldown e custo próprios.
- integration: Autoridade host, pontos observáveis, NO_MUTATION.
- validation: Blob JSON previamente conferido; target e NeoForge pinados, sem QA/paridade.

## magical-dart.md

- identity: ID dart_shooter/magical, JSON regular/ancient, codec e raridade, release source SHA-1.
- behavior: AffixEvents.modifyIncomingDamageTags(EntityInvulnerabilityCheckEvent):void HIGH, gate aether. MagicalDartAffix.modifyIncomingDamageTags exige entidade direta AbstractDart com affix da classe em AffixHelper.streamAffixes(projectile); acrescenta IS_MAGIC e BYPASSES_ARMOR ao DamageSource existente. Não cria dano, cast, alteração de magnitude, owner, RNG ou cooldown; não cancela evento nem garante bypass de todas as mitigações.
- parameters: Epic/Mythic, ancient condicional, peso 25 qualidade 0.1; sem multiplicador de dano próprio.
- targeting: Entidade direta AbstractDart, snapshot contendo affix válido; owner e alvo originais.
- costs: Sem mana, RNG ou CD próprios; uso de arma e munição nativos.
- integration: Snapshot e fallback isRanged delimitados; tags e autoria provider-native; NO_MUTATION.
- validation: Source e JSONs pinados, blob Git e consumidor 8.8.0; SHA-1 release apenas, sem QA.

## magical-potato.md

- identity: ID potato_cannon/magical, JSON regular/ancient, codec e raridade, release source SHA-1.
- behavior: AffixEvents.modifyIncomingDamageTags(EntityInvulnerabilityCheckEvent):void HIGH, gate create. MagicalPotatoAffix.modifyIncomingDamageTags exige entidade direta PotatoProjectileEntity com affix da classe em AffixHelper.streamAffixes(projectile); acrescenta IS_MAGIC e BYPASSES_ARMOR ao DamageSource existente. Não cria dano, cast, alteração de magnitude, owner, RNG ou cooldown; não cancela evento nem garante bypass de todas as mitigações.
- parameters: Epic/Mythic, ancient condicional, peso 25 qualidade 0.1; sem multiplicador de dano próprio.
- targeting: Entidade direta PotatoProjectileEntity, snapshot contendo affix válido; owner e alvo originais.
- costs: Sem mana, RNG ou CD próprios; uso de arma e munição nativos.
- integration: Snapshot e fallback isRanged delimitados; tags e autoria provider-native; NO_MUTATION.
- validation: Source e JSONs pinados, blob Git e consumidor 8.8.0; SHA-1 release apenas, sem QA.

## projectile-velocity.md

- identity: Handler proj, registro no event bus, versão e atributo host comprovados.
- behavior: Gates servidor/marker/owner, dois passes independentes de velocidade.
- parameters: Fórmula v*a, a1*a2, faixa e default do atributo, sem clamp próprio.
- targeting: Projectile, AbstractArrow no AA, owner LivingEntity contextual no join.
- costs: Sem cast, mana, cooldown, charges ou custo próprio do passe.
- integration: Markers persistíveis NeoForgeData e authority host, risco multiplicação dupla.
- validation: Sources addon, AA e NeoForge pinados; espelho vanilla complementar, sem QA/paridade.

## rarity-override-an-focus.md

- identity: IDs apothic_compats:an_focus, blobs 935ad34b4f32813368cfbc389f3d313818f5331a e 5b7cdca5338069541e2d18552ef0a684b3ac5b50, registro condicional demonstrado.
- behavior: RarityOverrideRegistry, LootRarity.getRules e LootRule.execute; substituição e ramos documentados.
- parameters: Matriz de tentativas, chances, sockets, filtros, upgrade e clamps.
- targeting: Categoria Curios/tag/ICurio, data map, validação da chave e gates.
- costs: N/A cast, mana, cooldown, charges e custo próprios.
- integration: Autoridade host, componentes de stack, NO_MUTATION.
- validation: 28 JSONs recuperados e fonte host pinada; sem QA/paridade.

## rarity-override-back.md

- identity: IDs apothic_compats:back, blobs 0e6cfdc62750ec20837ec04401851df82d6b2836 e 39b21e4fdd7b2b1844579ee26729d800c92ed8ce, registro condicional demonstrado.
- behavior: RarityOverrideRegistry, LootRarity.getRules e LootRule.execute; substituição e ramos documentados.
- parameters: Matriz de tentativas, chances, sockets, filtros, upgrade e clamps.
- targeting: Categoria Curios/tag/ICurio, data map, validação da chave e gates.
- costs: N/A cast, mana, cooldown, charges e custo próprios.
- integration: Autoridade host, componentes de stack, NO_MUTATION.
- validation: 28 JSONs recuperados e fonte host pinada; sem QA/paridade.

## rarity-override-belt.md

- identity: IDs apothic_compats:belt, blobs b44495d4fdb6cc0e4e06c54b4e9af1762032dc42 e 6d4c7da062159bd54736145799463ebfd4413913, registro condicional demonstrado.
- behavior: RarityOverrideRegistry, LootRarity.getRules e LootRule.execute; substituição e ramos documentados.
- parameters: Matriz de tentativas, chances, sockets, filtros, upgrade e clamps.
- targeting: Categoria Curios/tag/ICurio, data map, validação da chave e gates.
- costs: N/A cast, mana, cooldown, charges e custo próprios.
- integration: Autoridade host, componentes de stack, NO_MUTATION.
- validation: 28 JSONs recuperados e fonte host pinada; sem QA/paridade.

## rarity-override-body.md

- identity: IDs apothic_compats:body, blobs 40563d7966696086b77441f60eb1790c0001bdba e dccb854e1a85b2c5ed150da8c9b7af2f35d0e15d, registro condicional demonstrado.
- behavior: RarityOverrideRegistry, LootRarity.getRules e LootRule.execute; substituição e ramos documentados.
- parameters: Matriz de tentativas, chances, sockets, filtros, upgrade e clamps.
- targeting: Categoria Curios/tag/ICurio, data map, validação da chave e gates.
- costs: N/A cast, mana, cooldown, charges e custo próprios.
- integration: Autoridade host, componentes de stack, NO_MUTATION.
- validation: 28 JSONs recuperados e fonte host pinada; sem QA/paridade.

## rarity-override-bracelet.md

- identity: IDs apothic_compats:bracelet, blobs 466d217e268b711de473dc82d5b22243fa4f1a22 e c7ba82de7d426ad60b3efbdca95ba6ee1cedcd9d, registro condicional demonstrado.
- behavior: RarityOverrideRegistry, LootRarity.getRules e LootRule.execute; substituição e ramos documentados.
- parameters: Matriz de tentativas, chances, sockets, filtros, upgrade e clamps.
- targeting: Categoria Curios/tag/ICurio, data map, validação da chave e gates.
- costs: N/A cast, mana, cooldown, charges e custo próprios.
- integration: Autoridade host, componentes de stack, NO_MUTATION.
- validation: 28 JSONs recuperados e fonte host pinada; sem QA/paridade.

## rarity-override-brooch.md

- identity: IDs apothic_compats:brooch, blobs 2e1a1af84c3f45c09b9b6fa4988a80a62c58dfba e b7df8bbf377ca7a8f101075bab77dbc75874a5ab, registro condicional demonstrado.
- behavior: RarityOverrideRegistry, LootRarity.getRules e LootRule.execute; substituição e ramos documentados.
- parameters: Matriz de tentativas, chances, sockets, filtros, upgrade e clamps.
- targeting: Categoria Curios/tag/ICurio, data map, validação da chave e gates.
- costs: N/A cast, mana, cooldown, charges e custo próprios.
- integration: Autoridade host, componentes de stack, NO_MUTATION.
- validation: 28 JSONs recuperados e fonte host pinada; sem QA/paridade.

## rarity-override-charm.md

- identity: IDs apothic_compats:charm, blobs 3c1bf4a49cf4b6296451b88349c2dfe922e19bc6 e 54ffc98de39240dd0a1d85e9d425238bf53ab6e8, registro condicional demonstrado.
- behavior: RarityOverrideRegistry, LootRarity.getRules e LootRule.execute; substituição e ramos documentados.
- parameters: Matriz de tentativas, chances, sockets, filtros, upgrade e clamps.
- targeting: Categoria Curios/tag/ICurio, data map, validação da chave e gates.
- costs: N/A cast, mana, cooldown, charges e custo próprios.
- integration: Autoridade host, componentes de stack, NO_MUTATION.
- validation: 28 JSONs recuperados e fonte host pinada; sem QA/paridade.

## rarity-override-curio.md

- identity: IDs apothic_compats:curio, blobs 8e50fdafc30c97122e368340fe6f589d682cbc60 e 28632cbe46a56676691fd67a0c82f8d622dde554, registro condicional demonstrado.
- behavior: RarityOverrideRegistry, LootRarity.getRules e LootRule.execute; substituição e ramos documentados.
- parameters: Matriz de tentativas, chances, sockets, filtros, upgrade e clamps.
- targeting: Categoria Curios/tag/ICurio, data map, validação da chave e gates.
- costs: N/A cast, mana, cooldown, charges e custo próprios.
- integration: Autoridade host, componentes de stack, NO_MUTATION.
- validation: 28 JSONs recuperados e fonte host pinada; sem QA/paridade.

## rarity-override-feet.md

- identity: IDs apothic_compats:feet, blobs 78ab714bacf6e552d4bd0e0c12ba162158ed3c8f e b65c54f1b35dd610445eb9499b5b98220e9eebe0, registro condicional demonstrado.
- behavior: RarityOverrideRegistry, LootRarity.getRules e LootRule.execute; substituição e ramos documentados.
- parameters: Matriz de tentativas, chances, sockets, filtros, upgrade e clamps.
- targeting: Categoria Curios/tag/ICurio, data map, validação da chave e gates.
- costs: N/A cast, mana, cooldown, charges e custo próprios.
- integration: Autoridade host, componentes de stack, NO_MUTATION.
- validation: 28 JSONs recuperados e fonte host pinada; sem QA/paridade.

## rarity-override-hands.md

- identity: IDs apothic_compats:hands, blobs 098a0cf35ba01bb055a6765c04ceb55969b0eca4 e 51aca825ad8f614315cc31bc75256e9c4ca73cb1, registro condicional demonstrado.
- behavior: RarityOverrideRegistry, LootRarity.getRules e LootRule.execute; substituição e ramos documentados.
- parameters: Matriz de tentativas, chances, sockets, filtros, upgrade e clamps.
- targeting: Categoria Curios/tag/ICurio, data map, validação da chave e gates.
- costs: N/A cast, mana, cooldown, charges e custo próprios.
- integration: Autoridade host, componentes de stack, NO_MUTATION.
- validation: 28 JSONs recuperados e fonte host pinada; sem QA/paridade.

## rarity-override-head.md

- identity: IDs apothic_compats:head, blobs 190af9e3e9ca6ddd91e8f3f1d0ab706ba8dc6140 e 5831302736b6c7685115d9ba900dde2a5f3a9cf1, registro condicional demonstrado.
- behavior: RarityOverrideRegistry, LootRarity.getRules e LootRule.execute; substituição e ramos documentados.
- parameters: Matriz de tentativas, chances, sockets, filtros, upgrade e clamps.
- targeting: Categoria Curios/tag/ICurio, data map, validação da chave e gates.
- costs: N/A cast, mana, cooldown, charges e custo próprios.
- integration: Autoridade host, componentes de stack, NO_MUTATION.
- validation: 28 JSONs recuperados e fonte host pinada; sem QA/paridade.

## rarity-override-necklace.md

- identity: IDs apothic_compats:necklace, blobs e5782099fbbaca17b3ddb27ff144a8bc47116024 e 41a9f8c9b7c913c6c1a9f549a4d1995a1a0f3266, registro condicional demonstrado.
- behavior: RarityOverrideRegistry, LootRarity.getRules e LootRule.execute; substituição e ramos documentados.
- parameters: Matriz de tentativas, chances, sockets, filtros, upgrade e clamps.
- targeting: Categoria Curios/tag/ICurio, data map, validação da chave e gates.
- costs: N/A cast, mana, cooldown, charges e custo próprios.
- integration: Autoridade host, componentes de stack, NO_MUTATION.
- validation: 28 JSONs recuperados e fonte host pinada; sem QA/paridade.

## rarity-override-ring.md

- identity: IDs apothic_compats:ring, blobs 0e89cec48090daacccfbd26c193cda3b521d5732 e 8be6e40b1faa74a39d225133766d70de1ce11fef, registro condicional demonstrado.
- behavior: RarityOverrideRegistry, LootRarity.getRules e LootRule.execute; substituição e ramos documentados.
- parameters: Matriz de tentativas, chances, sockets, filtros, upgrade e clamps.
- targeting: Categoria Curios/tag/ICurio, data map, validação da chave e gates.
- costs: N/A cast, mana, cooldown, charges e custo próprios.
- integration: Autoridade host, componentes de stack, NO_MUTATION.
- validation: 28 JSONs recuperados e fonte host pinada; sem QA/paridade.

## rarity-override-rune.md

- identity: IDs apothic_compats:rune, blobs ed3d99babe838695075c06ce297dbbf535af2b21 e 887374abdd2af15092c7b6ba6fccce73cfe04702, registro condicional demonstrado.
- behavior: RarityOverrideRegistry, LootRarity.getRules e LootRule.execute; substituição e ramos documentados.
- parameters: Matriz de tentativas, chances, sockets, filtros, upgrade e clamps.
- targeting: Categoria Curios/tag/ICurio, data map, validação da chave e gates.
- costs: N/A cast, mana, cooldown, charges e custo próprios.
- integration: Autoridade host, componentes de stack, NO_MUTATION.
- validation: 28 JSONs recuperados e fonte host pinada; sem QA/paridade.

## salvaging-ars-nouveau-arcanist-armor.md

- identity: ID apothic_compats:salvaging/ars_nouveau/arcanist_armor, JSON 8f935be7de2715262061035d99d0a4818ef9a6b2, registro target fixado.
- behavior: Recipe match e execução menu/automation, todos matches.
- parameters: Inputs alternativos, ars_nouveau:magebloom_fiber 0..1, fórmula inteira e RNG.
- targeting: Ingredient por item, gate mod_loaded, RecipeManager e slots.
- costs: Consumo input, sem mana/cast/cooldown.
- integration: Autoridade host, inventário e NBT, NO_MUTATION.
- validation: JSON diretamente recuperado, registry e host pinados; sem QA/paridade.

## salvaging-ars-nouveau-battlemage-armor.md

- identity: ID apothic_compats:salvaging/ars_nouveau/battlemage_armor, JSON 2c1d0f6f7cc7f80e2098e29d76389c7b1e41399c, registro target fixado.
- behavior: Recipe match e execução menu/automation, todos matches.
- parameters: Inputs alternativos, ars_nouveau:magebloom_fiber 0..1, fórmula inteira e RNG.
- targeting: Ingredient por item, gate mod_loaded, RecipeManager e slots.
- costs: Consumo input, sem mana/cast/cooldown.
- integration: Autoridade host, inventário e NBT, NO_MUTATION.
- validation: JSON diretamente recuperado, registry e host pinados; sem QA/paridade.

## salvaging-ars-nouveau-sorceror-armor.md

- identity: ID apothic_compats:salvaging/ars_nouveau/sorceror_armor, JSON 30d3f7f015dae7bc46791e4479ba0d79355c478d, registro target fixado.
- behavior: Recipe match e execução menu/automation, todos matches.
- parameters: Inputs alternativos, ars_nouveau:magebloom_fiber 0..1, fórmula inteira e RNG.
- targeting: Ingredient por item, gate mod_loaded, RecipeManager e slots.
- costs: Consumo input, sem mana/cast/cooldown.
- integration: Autoridade host, inventário e NBT, NO_MUTATION.
- validation: JSON diretamente recuperado, registry e host pinados; sem QA/paridade.

## salvaging-cataclysm-black-steel-tools.md

- identity: ID apothic_compats:salvaging/cataclysm/black_steel_tools, JSON 6f614249970cbc9f21801252f9009ea3bc6aa617, registro target fixado.
- behavior: Recipe match e execução menu/automation, todos matches.
- parameters: Inputs alternativos, cataclysm:black_steel_ingot 0..1, fórmula inteira e RNG.
- targeting: Ingredient por item, gate mod_loaded, RecipeManager e slots.
- costs: Consumo input, sem mana/cast/cooldown.
- integration: Autoridade host, inventário e NBT, NO_MUTATION.
- validation: JSON diretamente recuperado, registry e host pinados; sem QA/paridade.

## salvaging-deeperdarker-stratus-armor.md

- identity: ID apothic_compats:salvaging/deeperdarker/stratus_armor, JSON 87ca460b006ecd281b89c4a8bc35123c63a01928, registro target fixado.
- behavior: Recipe match e execução menu/automation, todos matches.
- parameters: Inputs alternativos, deeperdarker:resonarium_plate 0..2, fórmula inteira e RNG.
- targeting: Ingredient por item, gate mod_loaded, RecipeManager e slots.
- costs: Consumo input, sem mana/cast/cooldown.
- integration: Autoridade host, inventário e NBT, NO_MUTATION.
- validation: JSON diretamente recuperado, registry e host pinados; sem QA/paridade.

## salvaging-deeperdarker-stratus-tools.md

- identity: ID apothic_compats:salvaging/deeperdarker/stratus_tools, JSON eca108ee9374f71bec98287572c4c0afaf59f1d2, registro target fixado.
- behavior: Recipe match e execução menu/automation, todos matches.
- parameters: Inputs alternativos, deeperdarker:resonarium_plate 0..2, fórmula inteira e RNG.
- targeting: Ingredient por item, gate mod_loaded, RecipeManager e slots.
- costs: Consumo input, sem mana/cast/cooldown.
- integration: Autoridade host, inventário e NBT, NO_MUTATION.
- validation: JSON diretamente recuperado, registry e host pinados; sem QA/paridade.

## salvaging-deeperdarker-warden-armor.md

- identity: ID apothic_compats:salvaging/deeperdarker/warden_armor, JSON 1d1d3342c7e174b4e9b45e3368c56a3e6ebbdca2, registro target fixado.
- behavior: Recipe match e execução menu/automation, todos matches.
- parameters: Inputs alternativos, deeperdarker:reinforced_echo_shard 0..2, fórmula inteira e RNG.
- targeting: Ingredient por item, gate mod_loaded, RecipeManager e slots.
- costs: Consumo input, sem mana/cast/cooldown.
- integration: Autoridade host, inventário e NBT, NO_MUTATION.
- validation: JSON diretamente recuperado, registry e host pinados; sem QA/paridade.

## salvaging-deeperdarker-warden-tools.md

- identity: ID apothic_compats:salvaging/deeperdarker/warden_tools, JSON 3653be824355d946abe92fbaaec9ea9df3e4cc7a, registro target fixado.
- behavior: Recipe match e execução menu/automation, todos matches.
- parameters: Inputs alternativos, deeperdarker:reinforced_echo_shard 0..2, fórmula inteira e RNG.
- targeting: Ingredient por item, gate mod_loaded, RecipeManager e slots.
- costs: Consumo input, sem mana/cast/cooldown.
- integration: Autoridade host, inventário e NBT, NO_MUTATION.
- validation: JSON diretamente recuperado, registry e host pinados; sem QA/paridade.

## salvaging-malum-malignant-stronghold-armor.md

- identity: ID apothic_compats:salvaging/malum/malignant_stronghold_armor, JSON 666ff68555f0359d7dea0f91ef581a2e9d51979d, registro target fixado.
- behavior: Recipe match e execução menu/automation, todos matches.
- parameters: Inputs alternativos, malum:malignant_pewter_plating 2..3, fórmula inteira e RNG.
- targeting: Ingredient por item, gate mod_loaded, RecipeManager e slots.
- costs: Consumo input, sem mana/cast/cooldown.
- integration: Autoridade host, inventário e NBT, NO_MUTATION.
- validation: JSON diretamente recuperado, registry e host pinados; sem QA/paridade.

## salvaging-malum-soulhunter-armor.md

- identity: ID apothic_compats:salvaging/malum/soulhunter_armor, JSON 99cf68c6a148ffe74adc8c4ec49d61c7247481f5, registro target fixado.
- behavior: Recipe match e execução menu/automation, todos matches.
- parameters: Inputs alternativos, malum:soulwoven_silk 2..3, fórmula inteira e RNG.
- targeting: Ingredient por item, gate mod_loaded, RecipeManager e slots.
- costs: Consumo input, sem mana/cast/cooldown.
- integration: Autoridade host, inventário e NBT, NO_MUTATION.
- validation: JSON diretamente recuperado, registry e host pinados; sem QA/paridade.

## salvaging-malum-soulstained-armor.md

- identity: ID apothic_compats:salvaging/malum/soulstained_armor, JSON 2b97bd6652ad60bd63ebfa69bdbdbf32a384972e, registro target fixado.
- behavior: Recipe match e execução menu/automation, todos matches.
- parameters: Inputs alternativos, malum:soul_stained_steel_plating 2..3, fórmula inteira e RNG.
- targeting: Ingredient por item, gate mod_loaded, RecipeManager e slots.
- costs: Consumo input, sem mana/cast/cooldown.
- integration: Autoridade host, inventário e NBT, NO_MUTATION.
- validation: JSON diretamente recuperado, registry e host pinados; sem QA/paridade.

## salvaging-malum-soulstained-tools.md

- identity: ID apothic_compats:salvaging/malum/soulstained_tools, JSON d87d52bdf5c24f025052b21ed52bfa3107340f19, registro target fixado.
- behavior: Recipe match e execução menu/automation, todos matches.
- parameters: Inputs alternativos, malum:soul_stained_steel_plating 1..2, fórmula inteira e RNG.
- targeting: Ingredient por item, gate mod_loaded, RecipeManager e slots.
- costs: Consumo input, sem mana/cast/cooldown.
- integration: Autoridade host, inventário e NBT, NO_MUTATION.
- validation: JSON diretamente recuperado, registry e host pinados; sem QA/paridade.

## scythe-cleaving.md

- identity: ID scythe/cleaving, JSON regular e ancient, categoria, codec e release source SHA-1 comprovados.
- behavior: ScytheCleavingAffix.doPostAttack(AffixInstance,LivingEntity,Entity):void exige servidor, força local >=0.98 e guarda estática desta classe falsa. Guarda true antes do RNG; nextFloat < chance e user Player. Até N tentativas Player.attack(candidate), decrementa por tentativa. O retorno getAttackStrengthScale(300) é descartado; NÃO escreve attackStrengthTicker=300 como Cleaving nativo. Não garante ataque carregado, dano fixo ou sucesso. Guarda limpa no retorno normal, sem finally, não protege outros procs.
- parameters: Epic chance 0,30–0,50 / 2–5 tentativas; Mythic 0,40–0,60 / 3–6; Ancient 0,80–1,00 / 3–6; passos 0,05 e 1. StepFunction e nível de affix delimitados.
- targeting: AABB do bloco do alvo original inflada 6 por eixo, não esfera. Exclui alvo original pelo argumento da consulta, atacante, mortos e não LivingEntity. Animal exige alvo original Animal; aldeão exige AbstractVillager; se alvo original Enemy exige Enemy; Player depende de AdventureConfig.cleaveHitsPlayers (default false no host 8.8.0). Sem LOS, ordenação por distância ou filtro de equipe adicional.
- costs: Sem mana, cooldown, charges ou cast próprios; custos e resultado nativos preservados.
- integration: Apotheosis/Malum/addon authority; distinção codec stock/registrado e NO_MUTATION.
- validation: JSONs e corpos source pinados, blobs da árvore Git, consumidores host 8.8.0; release SHA-1 proveniência apenas.

## scythe-thunderstruck.md

- identity: ID scythe/thunderstruck, JSON regular e ancient, categoria, codec e release source SHA-1 comprovados.
- behavior: JSON usa apotheosis:thunderstruck e não apothic_compats:scythe_thunderstruck. Consumidor efetivo stock nativo ThunderstruckAffix.doPostAttack(AffixInstance,LivingEntity,Entity):void, servidor e força local >=0.98. Para cada candidato cria mobAttack(user), acrescenta IS_LIGHTNING e BYPASSES_ARMOR e solicita hurt pelo StepFunction. Sem RNG, limite numérico de candidatos ou guarda local; não invoca LightningBolt, não muda ID de tipo de dano, não garante dano aceito ou bypass de toda mitigação. Autor direto/causador user.
- parameters: Epic 3–6 HP; Mythic 4–8 HP; Ancient 7–11 HP solicitados por candidato, passo 1. StepFunction e nível de affix delimitados.
- targeting: AABB do bloco do alvo original inflada 6 por eixo, não esfera. Exclui alvo original pelo argumento da consulta, atacante, mortos e não LivingEntity. Animal exige alvo original Animal; aldeão exige AbstractVillager; se alvo original Enemy exige Enemy; Player depende de AdventureConfig.cleaveHitsPlayers (default false no host 8.8.0). Sem LOS, ordenação por distância ou filtro de equipe adicional.
- costs: Sem mana, cooldown, charges ou cast próprios; custos e resultado nativos preservados.
- integration: Apotheosis/Malum/addon authority; distinção codec stock/registrado e NO_MUTATION.
- validation: JSONs e corpos source pinados, blobs da árvore Git, consumidores host 8.8.0; release SHA-1 proveniência apenas.

## skull-candle-stats.md

- identity: Mixin SkullCandleBlock e tile Amendments 2.3.5 exata; JAR addon/dados verificados.
- behavior: Leituras CANDLES e skull, fallback e condição de falha null; consumidor 1.6.2.
- parameters: Arcana 1,25×1..4; Quanta 5/10, clamp/precedência.
- targeting: Classe, BlockState/posição e tile; sem targeting entidade.
- costs: Getter puro; custo nativo.
- integration: EnchantmentStatBlock e estado herdado; NO_MUTATION.
- validation: SHA-256 e ZIP verificados, source pinado e offsets.

## staff-cleaving.md

- identity: ID staff/cleaving, JSON regular e ancient, categoria, codec e release source SHA-1 comprovados.
- behavior: StaffCleavingAffix.doPostAttack(AffixInstance,LivingEntity,Entity):void exige servidor, força local >=0.98 e guarda estática desta classe falsa. Guarda true antes do RNG; nextFloat < chance e user Player. Até N tentativas Player.attack(candidate), decrementa por tentativa. O retorno getAttackStrengthScale(300) é descartado; NÃO escreve attackStrengthTicker=300 como Cleaving nativo. Não garante ataque carregado, dano fixo ou sucesso. Guarda limpa no retorno normal, sem finally, não protege outros procs.
- parameters: Epic chance 0,30–0,50 / 2–5 tentativas; Mythic 0,40–0,60 / 3–6; Ancient 0,80–1,00 / 3–6; passos 0,05 e 1. StepFunction e nível de affix delimitados.
- targeting: AABB do bloco do alvo original inflada 6 por eixo, não esfera. Exclui alvo original pelo argumento da consulta, atacante, mortos e não LivingEntity. Animal exige alvo original Animal; aldeão exige AbstractVillager; se alvo original Enemy exige Enemy; Player depende de AdventureConfig.cleaveHitsPlayers (default false no host 8.8.0). Sem LOS, ordenação por distância ou filtro de equipe adicional.
- costs: Sem mana, cooldown, charges ou cast próprios; custos e resultado nativos preservados.
- integration: Apotheosis/Malum/addon authority; distinção codec stock/registrado e NO_MUTATION.
- validation: JSONs e corpos source pinados, blobs da árvore Git, consumidores host 8.8.0; release SHA-1 proveniência apenas.

## staff-thunderstruck.md

- identity: ID staff/thunderstruck, JSON regular e ancient, categoria, codec e release source SHA-1 comprovados.
- behavior: JSON usa apotheosis:thunderstruck e não apothic_compats:staff_thunderstruck. Consumidor efetivo stock nativo ThunderstruckAffix.doPostAttack(AffixInstance,LivingEntity,Entity):void, servidor e força local >=0.98. Para cada candidato cria mobAttack(user), acrescenta IS_LIGHTNING e BYPASSES_ARMOR e solicita hurt pelo StepFunction. Sem RNG, limite numérico de candidatos ou guarda local; não invoca LightningBolt, não muda ID de tipo de dano, não garante dano aceito ou bypass de toda mitigação. Autor direto/causador user.
- parameters: Epic 3–6 HP; Mythic 4–8 HP; Ancient 7–11 HP solicitados por candidato, passo 1. StepFunction e nível de affix delimitados.
- targeting: AABB do bloco do alvo original inflada 6 por eixo, não esfera. Exclui alvo original pelo argumento da consulta, atacante, mortos e não LivingEntity. Animal exige alvo original Animal; aldeão exige AbstractVillager; se alvo original Enemy exige Enemy; Player depende de AdventureConfig.cleaveHitsPlayers (default false no host 8.8.0). Sem LOS, ordenação por distância ou filtro de equipe adicional.
- costs: Sem mana, cooldown, charges ou cast próprios; custos e resultado nativos preservados.
- integration: Apotheosis/Malum/addon authority; distinção codec stock/registrado e NO_MUTATION.
- validation: JSONs e corpos source pinados, blobs da árvore Git, consumidores host 8.8.0; release SHA-1 proveniência apenas.

