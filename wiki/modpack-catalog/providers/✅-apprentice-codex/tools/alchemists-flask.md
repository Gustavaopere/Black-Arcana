# Alchemist's Flask

✅ Contrato técnico estático concluído · N2 · `STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`

## Identidade

Item `apprenticecodex:alchemists_flask` de Apprentice's Codex 1.0.1.1 (#038). Nome oficial em `assets/apprenticecodex/lang/en_us.json`, chave `item.apprenticecodex.alchemists_flask`. **Interpretação funcional** — Frasco que alimenta Extract e permite substituir a magia acionada.

Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`.

## Ativação e aceitação

A classe `item.flask.AbstractPotionFlaskItem` trata primeiro o caldeirão alquímico em `onItemUseFirst`. O cliente antecipa sucesso. O servidor busca de cima para baixo fluido compatível por receita ou `PotionFluid`, com mesmo item e componentes se já houver doses. Importa até o espaço livre em unidades inteiras de 250 mB drenados. Para poção vanilla fora da preferência, o jogador deve repetir em até 30 ticks inclusive com a mesma mão, posição e conteúdo. Sem importação, só exporta para caldeirão vazio, até o limite simulado de doses inteiras. Debita a exportação se o volume aceito for exato. `AlchemyBrewerBlockEntity` e `AtelierStationBlockEntity` também podem abastecer por `copyWithAddedDoses`.

Em `use`, o slot 0 do `ISpellContainer` único fornece a magia. Construção padrão, fabricação e tick servidor inicializam só se o componente faltar, com Extract I se habilitado. `normalizeImbuedSpellContainer` retém uma magia não nula e diferente de none. Ausência passa, rejeição falha. `tryCastSpell` pede `attemptInitiateCast` com `getLevelFor`, fonte SWORD, flag verdadeira e slot da mão. A solicitação genérica independe de doses.

## Efeitos, custos e parâmetros

Capacidade de `16 + 4 × Large Mug` doses de poção comum, arremessável, prolongada ou SimpleElixir. Prefere arremessável ou prolongada. Em `scaleEffect`, com R = Red Energy e G = Glow Energy, a duração em ticks é `max(1, round(d × (1 + 0,25R) / (1 + G)))` para níveis não negativos. Instantâneos conservam d. Amplificador = `max(0, original + G + adicional)`. Um uso desconta uma dose ou duas para poção fora da preferência, com piso zero mesmo se só houver uma. Mana e recarga próprias do reservatório são N/A.

[Extract](../nature/extract.md) requer um frasco válido, prioriza a mão principal ao buscar e revalida a mão e o conteúdo capturados antes de refazer a busca. Soma `max(0, floor((poder − 100)/100))` ao amplificador. Mantém prolongada ou converte em arremessável. Sem efeitos extraíveis não produz projétil. O servidor lança dos olhos −0,1 bloco com ajuste −20°, velocidade 0,5 e imprecisão 1. Só consome se `addFreshEntity` aceitar e o mesmo stack ainda estiver na mão.

Em Iron's Spells 3.16.4, `AbstractSpell.attemptInitiateCast` (BCI 39–164) submete a solicitação no servidor a `canBeCastedBy`, condições da magia e `SpellPreCastEvent`. O êxito inicia a conjuração. Em `castSpell` (55–225), `SpellOnCastEvent` fornece custo e nível. Com fonte que consome mana, fora de recast e respeitada a opção de criativo, o saldo vira `max(0, saldo − custo)` antes de `onCast`. A recarga depende da flag de execução, recast e opção de criativo. Alvo, dano, área e duração finais pertencem à magia executada.

## Autoria, estado e sincronização

O stack guarda em `CUSTOM_DATA/SpellcastersFlask` o representante unitário `StoredItem`, `StoredDoses` e eventual `ParticlesSuppressed`. A normalização no tick do servidor descarta conteúdo inválido e limita doses à capacidade. O inventário replica o stack. A confirmação de transferência é transitória por UUID, sem chave de dimensão. O conjurador é autor do projétil de Extract.

## Interoperabilidade

Uma perk de rendimento poderia observar `Extract.consumeResolvedDose`. Deduplicar Mastery pela execução aceita, incluindo quando o frasco usado pelo feitiço difere do iniciador. A proposta é hipotética. O provider mantém a decisão nativa. Black Arcana define a política de perks e Mastery, RPG Skill Tree cuida da progressão e Enshrouded da apresentação. Sem integração mutadora homologada.

## Evidências e validação

[Classe do item na revisão de referência](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/flask/AlchemistsFlask.java) · `registry.ItemRegistry.<clinit>` BCI 2092–2103 para `ALCHEMISTS_FLASK`. Reproduzir com `javap -c -p -s` em `jp.aquafactory.apprenticecodex.item.flask.AlchemistsFlask` e nos consumidores indicados, seguindo [escopo e comandos](../EXACT-1.0.1.1-N2-SCOPE.md) e [hashes](../EXACT-1.0.1.1-N2-EVIDENCE.json).

- `AlchemistsFlask` · `AlchemistsFlask$CastResult tryCastSpell(Player, ItemStack, InteractionHand)` · BCI 0–114
- `AbstractPotionFlaskItem` · `MobEffectInstance scaleEffect(ItemStack, MobEffectInstance)` · BCI 0–7
- `AbstractPotionFlaskItem` · `AbstractPotionFlaskItem$TransferPreview previewTransfer(Level, ItemStack, AlchemistCauldronTile)` · BCI 0–122

Cenários de referência em `gametest/equipment/flask`. Execução no pack, configuração efetiva e QA física — **NÃO VERIFICADO**. Em servidor com cliente, testar uma dose comum, duas mãos com conteúdos distintos, troca durante o cast, magia substituta e spawn recusado.
