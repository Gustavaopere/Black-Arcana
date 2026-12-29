# Soul Shatter — Ars Hex Unity 5.0.4b

✅ **Glifo `ars_hex:glyph_soul_shatter`** · `ars_hex` · `ars_hex-1.21.1-5.0.4b.jar` · SHA-1 `2354710ea312e2a6e0fbc3eb2dbafb8e06f10cf4` · Minecraft 1.21.1, NeoForge 21.1.250, Java 21.

Descrição técnica própria. [Manifesto de classes e dados](../EXACT-5.0.4b-N2-EVIDENCE.json) · [Reprodução e dependências](../README.md) · [Registros](../REGISTRIES.md). Classe de referência `com/alexthw/ars_hex/glyphs/EffectSoulShatter.class`, SHA-256 `56dede09ae3091f058fd7948cd31b4170fe809ebad990b7df0ac58397ff34d81`. Offsets decimais de `javap -p -c` antes das transformações do modpack.

## Identidade e aprendizagem

`ArsNouveauRegistry.registerCompatGlyphs` @0–11 testa `ModList.isLoaded("malum")`. `registerMalumGlyphs` e `register` encaminham o singleton ao `GlyphRegistry`. `EffectSoulShatter.<init>` @1–8 usa `ArsHex.prefix`. Único glifo do provider, `COUNTED_EXACT` e **+0 novas identidades** em relação ao [registro anterior](../EXACT-BINARY-GLYPH-5.0.4b.md). Fonte auxiliar `Alexthw46/Ars-Unity@b25528adf8c0135585cd6d654582efa147e0a227`.

`data/ars_hex/recipe/glyph_soul_shatter.json` exige Malum e usa `ars_nouveau:glyph`, XP 55, `ars_nouveau:manipulation_essence`, `malum:wicked_spirit` e `malum:soul_stained_steel_sword`. [Aquisição](../ACQUISITION.md) condicionada aos dados efetivos.

## Resolução, alvo e custo

**Tier II**. **Mana base 30**. **Amplify +3.0** no padrão, **limite explícito de Amplify 2**. `getCompatibleAugments` @1–17 aceita Amplify e Dampen. `getSchools` @0–19 retorna somente `SpellSchools.NECROMANCY` com Ars Elemental presente, como na modlist. Sem ele, delega ao pai, com conjunto vazio em `AbstractSpellPart.getSchools`. A escola habilita [desconto da foice](../equipment/enchanters-scythe.md) e não é uma das cinco mapeadas pela [compatibilidade com Iron’s](../systems/irons-spell-damage.md).

- `onResolveEntity` @1–7 ignora `ItemEntity`. A entidade vem do `EntityHitResult` do resolver. Sem busca, área, raio, projétil, duração ou cooldown próprios. O método de cast fornece alcance e geometria.
- `buildConfig` @7–18 usa `AbstractEffect.addDamageConfig/addAmpConfig`, com `damage=5` e `amplify=3`, ambos em [0, 2 147 483 647]. @11–67 pede `float(damage + amplify × SpellStats.getAmpMultiplier())`. `AugmentAmplify` soma 1 e `AugmentDampen` subtrai 1 ao builder. Com demais fatores neutros, pedidos 5/8/11 para 0/1/2 Amplify, 2 com um Dampen. O limite de augments não satura contribuições externas do builder.
- O preço final é do Ars Nouveau. `Spell.getCost` soma as partes com custo contextual dos augments. `SpellResolver.getExpendedCost` @7–61 desconta os equipamentos, publica `SpellCostCalcEvent$Post` e aplica piso zero. O valor 30 não inclui o método de cast.
- `buildDamageSource` @1–12 usa `MalumDamageTypes.VOODOO` e `DamageUtil.source` com `ServerLevel`. `ANFakePlayer.getOrFakePlayer` preserva jogador ou fornece o representante do nível. O caster passado ao cálculo de atributos pode diferir da autoria dessa fonte. Não atribuir Mastery ao representante.

## Dano e efeito posterior

Em Ars Nouveau 5.14.0, `IDamageEffect.canDamage` exclui aliados e alvos vivos com saúde ≤ 0. `attemptDamage` @9–107 soma modificador do `SpellStats` e `SPELL_DAMAGE_BONUS` do caster se presente. Pode usar `randomRolls` no ramo randomizado e repassar Fortune à fonte Ars. @110–219 publica `SpellDamageEvent$Pre`, relê fonte e valor, recusa cancelamento ou pedido não positivo e chama `Entity.hurt`. Só no sucesso registra a vítima e publica `Post`. O glifo descarta o booleano. Não considerar o pedido dano líquido.

O glifo **não implementa fórmula/RNG explícito de spirit-release**. Malum 1.8.2 inclui `malum:voodoo` em `#malum:can_soul_shatter`. `SoulDataHandler.exposeSoul` em dano posterior com dano original positivo pode abrir janela de 200 ticks. Uma morte elegível durante a janela passa pelo fluxo de [Spirit Spoils](../perks/spirit-spoils.md). Trocar a fonte pode perder a exposição ou alterar a [classificação de magia](../systems/damage-tags.md). Preservar o processamento único da morte.

**⚠️ NÃO VERIFICADO no runtime físico:** testar Amplify, Dampen, anulador em Pre, caster de máquina, aliado, janela expirada e mudança de dono do golpe letal. Medir débito, dano aceito, estado da vítima e recompensa separadamente.


**Escopo** — `STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED`. Black Arcana preserva um único processamento no servidor. RPG Skill Tree e Enshrouded não devem atribuir progressão, custo ou perigo a um callback sem confirmar sua origem e resultado. Manter a integração desativada se faltar o contrato.
