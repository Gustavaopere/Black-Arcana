# Familiologist — bônus de atributos por familiares invocados

**⚠️ Contrato técnico parcial · Alshanex 5.1 · consumidor de dano e 12 holders confirmados; resolução condicional de Bard pendente.**

## 1. Identidade e proveniência

Passiva do conjunto `alshanex_familiars:familiar_armor` (familiar_helmet, familiar_chestplate, familiar_leggings, familiar_boots). Não é o efeito de sobrevivência do pet, que tem evento e contador próprios em [ficha](familiologist-familiar-survival.md). Minecraft 1.21.1, NeoForge, Java 21. JAR publicado `alshanex_familiars-1.21.1_v5.1.jar` (CF 9681347), SHA-1 `063a3422929d55ff2d96f5a3b4822ef3d933ac8e`, SHA-256 `5044b0c905e73d3c986e395fa0e8c68eff509b4aba6e735c9639bb42d55d86d2`. [Dossiê SHA-exato](../EXACT-5.1-EQUIPMENT-CONSUMERS.md#familiologist). A modlist declara a versão; identidade física local não demonstrada.

## 2. Gatilho e condições

`AFArmorSets.register()V @9` inicializa FamiliarArmorBonusHandler com a definição FAMILIAR_SET. `onPlayerTick(PlayerTickEvent$Post)V` exige ServerPlayer e tickCount % 20 = 0, set completo, attachment PlayerFamiliarData e pelo menos um familiar resolvido. Sem set/dados/lista limpa modificadores registrados. `resolveFamiliars(ServerPlayer,Set)List` resolve UUIDs na dimensão atual e exige AbstractSpellCastingPet e isAlive; não testa dono novamente ou casa neste helper. Alvo do bônus é o jogador, não o pet.

## 3. Efeitos e parâmetros

1. Resistência a dano de familiares: n = tamanho da lista viva. Coeficiente R(n)=0 se n<=0, 0,5 se n=1, 0,05 se n>=10, e max(0,05,min(0,5,0,5−0,45×ln(n)/ln(10))) para 2–9. O produtor aplica `ADD_MULTIPLIED_BASE` ao atributo FamiliarsLib FAMILIAR_RESIST, ID `alshanex_familiars:familiar_armor_damage_reduction`. `FDamageSources.getFamiliarsResist(LivingEntity)F` retorna 2−softCap(valor efetivo FAMILIAR_RESIST), e preHitEffects multiplica o dano recebido pelo pet pelo valor retornado, lendo o atributo do summoner. R não é, por si só, a porcentagem final de redução de qualquer dano.
2. Bônus mágico: `collectPreferredAttributes(List)Map` filtra pets com getPreferredPowerAttribute()!=null, embaralha e limita a 10 quando >10, conta por holder. Soma limitada S=min(10,soma das contagens); quando S>0, parcela 0,25/S (default totalMagicBonus=0,25 declarado em <clinit>, init(set) não o altera), multiplicada pela contagem do holder limitada, aplicada ao próprio jogador por ADD_MULTIPLIED_BASE. A seleção aleatória pode variar com recálculos. Os holders preferidos de doze entidades foram confirmados (abaixo); Bard delega a TunesCompat. O handler não cobra mana ou consumível, não cria dano direto, projétil, raio ou cooldown de cast.

## 4. Grafo técnico

Classe `net.alshanex.alshanex_familiars.event.FamiliarArmorBonusHandler`, SHA-256 `258fcb0daddbb61f34ad0e63ed033e9bae4ad107f83c4521c36e575e6c0`. Métodos:
- onPlayerTick(Lnet/neoforged/neoforge/event/tick/PlayerTickEvent$Post;)V: @22–46 cadência/set, @69–95 roster, @110–127 R/modificador, @143–193 contagens e parcela, @259–340 aplicação, @356–437 limpeza/retenção de IDs.
- computeDamageReduction(I)D: @1–21 bordas, @27–58 log/clamp.
- collectPreferredAttributes(Ljava/util/List;)Ljava/util/Map;: @6–24 filtro, @39–52 shuffle/subList, @95–117 merge holder.
- applyModifier(ServerPlayer,Holder/DeferredHolder,ResourceLocation,double,AttributeModifier.Operation)V: @2 atributo, @16 remove por ID, @33 addTransientModifier.
- clearAllModifiers(ServerPlayer)V e onPlayerLogout/Clone: registro em memória por UUID, limpeza ao perder condição/logout; clone remove entrada de original. A restauração após mudança de dimensão/clone é QA física.

## 5. Interoperabilidade

Separar bônus recebido pelo jogador e o compartilhamento inverso do Familiar Spellbook para os pets. O valor efetivo do dono pode alimentar a fórmula do livro; não duplicar o multiplicador nem tratar o bônus como cast. A distribuição por tipo depende da amostra nativa. Pontos observáveis: atributos, ID de modificador, handlers de tick e rotina do consumidor. Nenhum hook mutador homologado.

## 6. Validação e lacunas

[Run 47588758355, job 145889922915](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588758355/job/145889922915) sucesso; reproduzir com sonda Switcheroo e três publishers pinados. [Assinaturas/hashes](../EXACT-5.1-EQUIPMENT-CONSUMERS.md). A prova [47596409251](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47596409251/job/145914310754) fechou o consumidor final e 12 holders; falta a implementação de TunesCompat.getBardPowerAttribute e seu gate de compatibilidade. `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `provider_universe_closed=false`.

## 7. Consumidor de dano e afinidades verificadas

`FDamageSources.preHitEffects(LivingIncomingDamageEvent)V` consulta source.getDirectEntity e, alternativamente, source.getEntity para identificar AbstractSpellCastingPet. No ramo pet atacante, resolve summoner; se UUID do dono coincide com vítima, solicita cancelamento, senão quando summoner é LivingEntity multiplica amount pelo atributo FAMILIAR_DAMAGE do dono. Independentemente, se vítima for AbstractSpellCastingPet com summoner LivingEntity, multiplica amount por `2 − softCap(FAMILIAR_RESIST efetivo do summoner)`. Portanto a resistência do conjunto protege os familiares elegíveis contra dano recebido, não todo dano do jogador. Atributos FamiliarsLib são declarados com base 1, faixa −100..100 e syncable; o modificador do conjunto atua sobre essa base. Soft cap confirmado no host (ver Cracked Hourglass). Não inferir prioridade/resultado de outros listeners ou QA de dano efetivo.

`getPreferredPowerAttribute()Holder`: Archmage e Summoner → ELDRITCH; Cleric → HOLY; DragonWarrior → ENDER; Druid e Plague → NATURE; Frostling → ICE; Hunter e Illusionist → EVOCATION; Mage → LIGHTNING; Necromancer → BLOOD; Scorcher → FIRE. Bard → TunesCompat.getBardPowerAttribute(), com registro da entidade condicionado à presença de Tunes; resolução do holder ainda não fechada. [Localizadores](../EXACT-5.1-NATIVE-ITEM-CONSUMERS.md).
