# ASUtils — leitura de spells, desbloqueio e parâmetros auxiliares

**Classe:** `net.acetheeldritchking.aces_spell_utils.utils.ASUtils` · **Tipo:** helpers públicos do provider, não `AbstractSpell` nem mutating hook estável comprovado. **Estado:** ✅ contrato estático source-pinned delimitado; binário/QA/host não homologados.

## Contratos Java observados

| API do source | Comportamento exato relevante | Limitação para perks |
|---|---|---|
| `hasCurio(Player, Item)` | Procura um Curio equipado via `CuriosApi.getCuriosHelper().findEquippedCurio` | Não inventar slot nem política de equip |
| `isLongAnimCast(AbstractSpell)` / `isContAnimCast(AbstractSpell)` | Compara `spell.getCastType()` com `LONG` ou `CONTINUOUS` | Tipo não equivale a duração ou cast bem-sucedido |
| `getSpellsFromTag(TagKey<AbstractSpell>)` | Percorre `SpellRegistry.getEnabledSpells()`, consulta holder do registry do Iron's e filtra `holder.is(tag)` | Não lista spells desabilitados nem define quem pode usá-los |
| `isValidUnlockItemInInventory(Item, Player)` | Busca identidade exata do `Item` no inventário e retorna boolean | Não desbloqueia spell por si |
| `isValidConsumableUnlockItemInInventory(Item, Player)` | Busca identidade do item; chama `ItemStack.shrink(1)` no primeiro encontrado e retorna boolean | **Mutação imediata**, sem transação/side-check visível no helper; não chamar só para consultar elegibilidade |
| `getDamageForAttributes(..., attr1[, attr2[, attr3]], modifier)` | `modifier * (spell.getSpellPower(spellLevel, entity) + soma(entity.getAttributeValue(attrN)))` | Calcula valor de conveniência, **não** dano final liquidado; risco de dupla aplicação |
| `spawnParticlesInCircle` / `spawnParticlesInRing` | Envia `count` partículas em uma circunferência, ou `3*count` em três anéis, usando `MagicManager.spawnParticles` | Geometria **visual**, sem AOE/hit ou range confirmado |
| `isUnderTheSun(Level, LivingEntity)` | Exige dia, lado não cliente, luz > 0.5, céu visível e exclusão de água/chuva/bolhas/neve | Predicado ambiental, não condição canônica de cast |
| `isBossEntity(EntityType)` | Testa tag `BOSS_LIKE_ENTITES` do provider | Tag não é diagnóstico genérico de boss |
| `basicDamageCap(amount,min,max)` | `Mth.clamp` | Não assume caps de dano aplicados automaticamente |

## Parâmetros auxiliares e condições de chamada

`spawnParticlesInCircle(count,radius,yHeight,particleSpeed,entity,particle)` usa centro `entity.position()`, plano X/Z e Y=`entity.Y+yHeight`; cada chamada pede uma partícula com deltas zero e force=false. `spawnParticlesInRing` repete isso para três raios independentes. O ângulo vem de **`Math.toRadians(360/count)*i` com divisão inteira**: counts que não dividem 360 produzem espaçamento truncado e count>360 produz ângulo zero em todas as amostras. Count≤0 não entra nos loops. Não há clamp local de count/radius/speed nem budget total; corrigir ou validar no consumidor antes de prometer circunferência uniforme ou custo máximo.

As buscas de unlock percorrem `player.getInventory().getContainerSize()` por identidade `== Item`, sem consultar Curios nem tag/NBT. A variante consumível reduz o primeiro stack correspondente e retorna imediatamente, sem grant/rollback de desbloqueio. `getEyeHeight` retorna Y mundial + eyeHeight − **0.2**; `getChunkPos` usa X/Z `>>4`; `convertTicksToTime` usa ticks/20 inteiro e formata `mm:ss`. O nome público é **`rbgToVector3F`** (grafia do source): divide r/g/b por **255F**, sem clamp 0..255. Nenhum desses métodos muda geometria ou recurso de uma spell.

## Ausências deliberadas

O helper não fornece API segura verificada para modificar distância, alvo, raio real, tempo/cooldown, mana ou tamanho de projétil de spells Iron's. `getEyeHeight`, `getChunkPos`, `convertTicksToTime`, `rainbowName` e o tooltip de casting existem como utilidades mas não são hooks autoritativos de perks. O último usa `ClientMagicData` e dados do jogador local — apresentação cliente.

**Fonte exata:** [`utils/ASUtils.java`](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/utils/ASUtils.java). Cuidado especial: `shrink(1)` deve ser protegido por transação/side do chamador; não reutilizar esse método como validação read-only.

**Proveniência:** AceTheEldritchKing/Aces_Spell_Utils @ `a0b2f4c2fcfa938c8e47239279c77c2ef82647ac`, source `1.2.7.2-1.21.1`. O catálogo físico referencia `aces_spell_utils-1.2.7.2-1.21.1.jar`, sem prova independente de paridade classfile. Build desta revisão usa Iron's `3.16.2`, versus pack `3.16.4`.

**Gate:** `source_pinned=true`; `mutating_hook=NOT_VERIFIED`; `physical_qa=NOT_TESTED`; `claim_scope=STATIC_TECHNICAL_CATALOG_ONLY`; `mutation=NO_MUTATION`. Não gera spell registrado, proc, atributo, perk ou adapter novo. Black Arcana preserva seu runtime mágico; Iron's controla casting/mana/cooldown dos seus spells; RPG Skill Tree controla progressão somente via contrato real.

## Contrato técnico estático — revisão 05/12/2026

- **Identidade:** Ace's Spell Utils / `aces_spell_utils`, Minecraft 1.21.1, NeoForge, Java 21; versão instalada `1.2.7.2-1.21.1` segundo [modlist ordinal #003](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/d487474675ac20a6fd11491c9e26fc1a031302e0/PROJECT-INSTRUCTIONS/modlist/modlist.md). JAR `aces_spell_utils-1.2.7.2-1.21.1.jar`, release [8789930](https://www.curseforge.com/minecraft/mc-mods/aces-spell-utils/files/8789930), SHA-1 `8cbcd535a0b19bef49504c0b5ecafcbcd1cb1cca` e SHA-256 `da3ec5f0201ff87d52df0d952b8ed379e77b8a5d98666558ec4bea0805fe97be` de proveniência publisher conforme [evidência anterior](../EVIDENCE-AND-PROVENANCE.md). A modlist também atualizou o host Iron's (#342) para 3.16.4; fonte Ace compila contra 3.16.2, sem paridade de host inferida.
- **Ativação e consumidor:** Métodos static: hasCurio(Player,Item):boolean, isLongAnimCast(AbstractSpell):boolean, isContAnimCast(AbstractSpell):boolean, getSpellsFromTag(TagKey<AbstractSpell>):List<AbstractSpell>, isValidUnlockItemInInventory(Item,Player):boolean e isValidConsumableUnlockItemInInventory(Item,Player):boolean. Os dois últimos percorrem getContainerSize e retornam no primeiro Item por identidade; somente consumível chama shrink(1), sem grant ou rollback.
- **Parâmetros:** getDamageForAttributes(AbstractSpell,LivingEntity,int,Holder<Attribute> ×1–3,float):float devolve cast float de modifier*(spellPower+soma dos atributos double); basicDamageCap(float,float,float):float delega a Mth.clamp. Partículas: count por raio, theta=radians(int(360/count))*i, centro entity.position, deltas zero, speed fornecido, force=false. Eye Y-0.2, chunk X/Z>>4, ticks/20, RGB/255F sem clamp. rainbowName(String,float) usa hue=((i*40)+(ticks*speed))%360/360f, HSB saturation/value 1; ticks=0 se level nulo.
- **Targeting:** Player ou LivingEntity explícito; enabled spells filtrados pelo holder/tag, não todos registrados. isUnderTheSun exige dia, servidor, light>0.5, céu visível no olho e ausência água/chuva/bolha/neve atual ou anterior. Não há AOE de hit nos helpers visuais.
- **Custos e efeitos:** Consumível remove exatamente 1 do primeiro stack por chamada que encontra Item; sem side guard ou transação local. Demais métodos não debitam mana nem cooldown. Resultado da fórmula de dano é solicitação numérica, não liquidação.
- **Autoria, estado e persistência:** handleCastingImplementTooltip(ItemStack,LocalPlayer,List<Component>,boolean) usa ClientMagicData, exige seleção não nula e spellData != EMPTY, insere header/indent/keybind e usa índice de texto avançado ou fim; UI sem autoridade. Sem persistência própria, shrink altera stack em memória; nenhuma sync ou rollback explícita.
- **Interoperabilidade:** Identidade de item e consulta de tag/atributo são APIs observáveis; não chamar variante consumível em validação read-only. Caller é authority da transação, Iron's dos recursos; NO_MUTATION para integração futura. `NO_MUTATION`, fail-closed.
- **Validação reproduzível:** fontes oficiais relidas no commit `a0b2f4c2fcfa938c8e47239279c77c2ef82647ac`: [ASUtils.java](https://github.com/AceTheEldritchKing/Aces_Spell_Utils/blob/a0b2f4c2fcfa938c8e47239279c77c2ef82647ac/src/main/java/net/acetheeldritchking/aces_spell_utils/utils/ASUtils.java). Localizar os símbolos, condições e valores acima; confrontar os caminhos e hashes de origem no [manifesto](../SOURCE-CATALOG-MANIFEST-1.2.7.2.json). O contrato certifica somente a cadeia causal declarada da fonte pinada para este objeto, grau `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`; SHA do JAR é proveniência da release, sem nova inspeção de bytecode nem comprovação de equivalência dos métodos. Config/datapack instalado, linkage host 3.16.4 e QA física não verificados. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`.
