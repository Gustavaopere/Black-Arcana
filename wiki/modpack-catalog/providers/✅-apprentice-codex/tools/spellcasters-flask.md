# Spellcaster's Flask

✅ Contrato técnico estático concluído · N2 · `STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`

## Identidade

Item `apprenticecodex:spellcasters_flask` de Apprentice's Codex 1.0.1.1 (#038). Nome oficial em `assets/apprenticecodex/lang/en_us.json`, chave `item.apprenticecodex.spellcasters_flask`. **Interpretação funcional** — Armazena doses de poção e as aplica ao próprio consumidor.

Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`.

## Ativação e aceitação

A classe `item.flask.AbstractPotionFlaskItem` trata primeiro o caldeirão alquímico em `onItemUseFirst`. O cliente antecipa sucesso. O servidor busca de cima para baixo fluido compatível por receita ou `PotionFluid`, com mesmo item e componentes se já houver doses. Importa até o espaço livre em unidades inteiras de 250 mB drenados. Para poção vanilla fora da preferência, o jogador deve repetir em até 30 ticks inclusive com a mesma mão, posição e conteúdo. Sem importação, só exporta para caldeirão vazio, até o limite simulado de doses inteiras. Debita a exportação se o volume aceito for exato. `AlchemyBrewerBlockEntity` e `AtelierStationBlockEntity` também podem abastecer por `copyWithAddedDoses`. Se a interação não for consumida, `onItemUseFirst` cede ao Alchemy Brewer. Nos demais casos inicia a bebida se houver jogador, saldo e efeitos extraíveis. `use` no ar normaliza o saldo e exige o mesmo conteúdo. Poção vanilla incompatível com a preferência gera aviso. Interromper antes de `finishUsingItem` evita o consumo final.

## Efeitos, custos e parâmetros

Capacidade `8 + 2 × Large Mug` doses. Prefere poção comum e também guarda arremessável, prolongada ou SimpleElixir. Duração da bebida em ticks `max(1, round(32 × max(0,1, 1 − 0,1 × min(Guzzle,9))))`. Em `scaleEffect`, com R = Red Energy e G = Glow Energy, a duração em ticks é `max(1, round(d × (1 + 0,25R) / (1 + G)))` para níveis não negativos. Instantâneos conservam d. Amplificador = `max(0, original + G + adicional)`. Um uso desconta uma dose ou duas para poção fora da preferência, com piso zero mesmo se só houver uma. Mana e recarga próprias do reservatório são N/A. O adicional é zero nesta via. `finishUsingItem` no servidor tenta aplicar cada efeito instantâneo com fator 1 e o consumidor nos três papéis de entidade. Nos demais chama `addEffect`. Havendo efeitos extraídos desconta o saldo mesmo se houver resistência. Sem projétil, área ou segundo alvo ao beber.

## Autoria, estado e sincronização

O stack guarda em `CUSTOM_DATA/SpellcastersFlask` o representante unitário `StoredItem`, `StoredDoses` e eventual `ParticlesSuppressed`. A normalização no tick do servidor descarta conteúdo inválido e limita doses à capacidade. O inventário replica o stack. A confirmação de transferência é transitória por UUID, sem chave de dimensão. Há gatilho de consumo no ServerPlayer, estatística de uso e GameEvent.DRINK. A via de recarga do [Luminous Device](luminous-device.md) pode extrair uma dose separadamente.

## Interoperabilidade

Uma perk de duração em `scaleEffect` deve considerar consumidores compartilhados. Mastery só por bebida concluída e elegível, sem contar cada efeito ou transferência. A proposta é hipotética. O provider mantém a decisão nativa. Black Arcana define a política de perks e Mastery, RPG Skill Tree cuida da progressão e Enshrouded da apresentação. Sem integração mutadora homologada.

## Evidências e validação

[Classe do item na revisão de referência](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/flask/SpellcastersFlask.java) · `registry.ItemRegistry.<clinit>` BCI 2075–2086 para `SPELLCASTERS_FLASK`. Reproduzir com `javap -c -p -s` em `jp.aquafactory.apprenticecodex.item.flask.SpellcastersFlask` e nos consumidores indicados, seguindo [escopo e comandos](../EXACT-1.0.1.1-N2-SCOPE.md) e [hashes](../EXACT-1.0.1.1-N2-EVIDENCE.json).

- `SpellcastersFlask` · `InteractionResultHolder<ItemStack> use(Level, Player, InteractionHand)` · BCI 0–49
- `SpellcastersFlask` · `int getUseDuration(ItemStack, LivingEntity)` · BCI 0–15
- `SpellcastersFlask` · `ItemStack finishUsingItem(ItemStack, Level, LivingEntity)` · BCI 0–136
- `SpellcastersFlask` · `void applyScaledEffect(ItemStack, LivingEntity, MobEffectInstance)` · BCI 0–60
- `AbstractPotionFlaskItem` · `MobEffectInstance scaleEffect(ItemStack, MobEffectInstance)` · BCI 0–7

Execução no pack, configuração efetiva e QA física — **NÃO VERIFICADO**. Em servidor com cliente, testar bebida interrompida, última dose arremessável, efeito recusado, Guzzle no teto e caldeirão com mistura.
