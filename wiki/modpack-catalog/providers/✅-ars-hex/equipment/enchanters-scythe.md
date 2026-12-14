# Enchanter's Scythe — contrato causal de equipamento | Ars Hex 5.0.6

**Tipo de evidência:** `SHA_EXACT_BINARY_BEHAVIOR` — identidade de registry, construtor, `hurtEnemy`, `getManaDiscount`, `inventoryTick`, boomerang/Reactive seam e implementações `ICasterTool`/`IManaDiscountEquipment` comprovados no classfile do JAR físico 5.0.6; **⚠️ execução/configuração/recipe/Survival condicionados**.

## Identidade

- **Registro de item no JAR físico 5.0.6:** `ars_hex:enchanter_scythe`, condicionado a Malum (`ModList.isLoaded("malum")`), factory `new EnchanterScythe(Tiers.NETHERITE, -4F, 0F, 3.0F, LodestoneItemProperties().stacksTo(1))`. Não reinterpretar os três floats do constructor de Malum como stats finais sem verificar o parent `MagicScytheItem`.
- **Mod ID:** `ars_hex`; JAR instalado `ars_hex-1.21.1-5.0.6.jar`; SHA-256 físico `C64F79A5909DC9B5BAFF54407F1153717F416871583FC845DD3F8F74959FB2B4`; SHA-1 `C29A6E3C883BD2F74C08BA06BF92BC88B0407B78`; 374.913 bytes.
- **Classfile auditado:** `com.alexthw.ars_hex.malum.EnchanterScythe`; SHA-256 do classfile `61eb11896b7939daffd6c2cba5c1748e4f752fc2721db6141417ffe3baeab52c`; major version 65 (Java 21); flags `ACC_PUBLIC, ACC_SUPER`.
- **Classe:** `extends MagicScytheItem implements ICasterTool, IManaDiscountEquipment`. **Equipamento com spell-on-hit, não novo spell ID.**

## Pontos reais de controle (bytecode 5.0.6)

| Eixo para perk | Contrato verificável no bytecode | Evidência classfile |
|---|---|---|
| Entrada/trigger | `hurtEnemy(stack,target,attacker)` constrói `SpellContext` e chama `resolver.onCastOnEntity(..., target, MAIN_HAND)` antes de `super.hurtEnemy` | `hurtEnemy` bytecode: `new SpellContext`, `invokestatic SpellResolver.getResolver`, `invokevirtual onCastOnEntity` |
| Tipo de alvo | entidade atingida `target: LivingEntity`; `EntityHitResult(target)` | `new EntityHitResult(target)` no bytecode |
| Spell scribing | recusa qualquer `AbstractCastMethod` na recipe original; `scribeModifiedSpell` antepõe `MethodTouch.INSTANCE` | `scribeModifiedSpell`: `MethodTouch.INSTANCE` getstatic + prepend |
| Poder/dano/AOE | dependem das spell parts inscritas e do host `SpellResolver`; a foice não publica setter próprio de damage/range/AOE | nenhum setter público no classfile |
| Mana discount | `ceil(Σ[part ∈ NECROMANCY] 0.2 * part.getCastingCost())` | `getManaDiscount`: loop `Spell.unsafeList()`, `NECROMANCY.isPartOfSchool`, `getCastingCost`, `dconst_0 0.2 dmul`, `dadd`, `invokestatic Mth.ceil` |
| Repair | `inventoryTick` chama `RepairingPerk.attemptRepair` para entidade `Player` | `inventoryTick`: `instanceof Player`, `invokestatic RepairingPerk.attemptRepair` |
| Boomerang | `LivingDamageEvent.Post` com `ScytheBoomerangEntity`, item `ICasterTool` e owner `LivingEntity` chama `item.hurtEnemy(...)`; caso contrário ramo Reactive condicional | `MalumCompat.workaround`: `instanceof ScytheBoomerangEntity`, `getDirectEntity`, `ICasterTool` cast, `hurtEnemy` call |
| Tempo/cooldown | não declarados diretamente neste wrapper; determinados por spell Ars/Malum e seus hosts | N/A no classfile |
| Segurança | `SpellContext` usa cast `(ServerLevel) target.level()` sem guarda local demonstrada | `(ServerLevel) target.level()` no bytecode |

## Fórmulas exatas do bytecode 5.0.6

### `getManaDiscount(Spell spell)`
```
double sum = 0.0;
for (SpellPart part : spell.unsafeList()) {
    if (SpellSchools.NECROMANCY.isPartOfSchool(part)) {
        sum += 0.2 * part.getCastingCost();
    }
}
return Mth.ceil(sum);
```
- Bytecode: `dconst_0` (sum), loop `aload spell` → `invokevirtual unsafeList` → iterator, `getstatic SpellSchools.NECROMANCY`, `invokevirtual isPartOfSchool`, `ifne` body, `aload part` → `invokevirtual getCastingCost` → `d2d`, `ldc2_w 0.2` → `dmul` → `dadd`, fim loop → `invokestatic Mth.ceil(double)` → `d2i` → `ireturn`.

### `hurtEnemy(ItemStack, LivingEntity, LivingEntity)`
1. `SpellContext ctx = new SpellContext(caster, SpellContext.Origin.MAIN_HAND, EntityHitResult(target), null, 0, false);`
2. `SpellResolver.getResolver(caster).onCastOnEntity(stack, ctx, target);`
3. `return super.hurtEnemy(stack, target, attacker);`

### `inventoryTick(ItemStack, Level, Entity, int, boolean)`
```java
if (entity instanceof Player player) {
    RepairingPerk.attemptRepair(stack, player);
}
```

### Boomerang/Reactive seam (`MalumCompat.workaround`)
```java
if (event.getSource().getDirectEntity() instanceof ScytheBoomerangEntity boomerang) {
    ItemStack stack = boomerang.getItem();
    if (stack.getItem() instanceof ICasterTool tool && event.getEntity() instanceof LivingEntity owner) {
        tool.hurtEnemy(stack, (LivingEntity) event.getSource().getEntity(), owner);
    }
} else if (/* Reactive condition */) {
    // Reactive path
}
```

## Riscos prioritários para perk/Mastery
1. **Proveniência:** evento `LivingDamageEvent.Post` pode acionar `hurtEnemy` sem cast voluntário novo. Não contar hit do boomerang + resolver filho como múltiplos casts ou Mastery sem ID canônico.
2. **Recursos:** `IManaDiscountEquipment` devolve desconto ao host; não presumir que `resolver.onCastOnEntity` prove cobrança/fracasso/sucesso da transação de mana. Testar no servidor com valores antes/depois.
3. **Alteração de alvo/área:** não há API publicada aqui para converter `target` em AOE. Uma perk que faça isso precisa hook no próprio `SpellResolver`/provider, se existir e for seguro, e validação de claims/budgets.
4. **Idempotência:** testar hit corpo a corpo, boomerang, enchant Reactive, golpe bloqueado, múltiplas vítimas, logout/relog, e repetição por evento; medir efeitos emitidos e cobranças exatamente uma vez por ingresso elegível.
5. **Compatibilidade:** Ars 5.13.1/Malum 1.8.2/Lodestone 1.8.2 e pacote físico ainda não testados em cliente/dedicated servidor conjunto.

**Conclusão de engenharia:** bytecode causal e fórmulas conhecidas; **⚠️ runtime real e atribuição de evento pendentes / ⛔ adapter perk, Mastery, retarget ou mudança de DamageType não habilitados**.

## Proveniência
- Classfile SHA-256: `61eb11896b7939daffd6c2cba5c1748e4f752fc2721db6141417ffe3baeab52c` (extraído de `ars_hex-1.21.1-5.0.6.jar`)
- `javap -cp scratch/ars-hex-506 -p -c -v com.alexthw.ars_hex.malum.EnchanterScythe` → `scratch/enchanters-scythe-bytecode.txt`
- [Factory e ramo do boomerang — `MalumCompat.java#L29-L46`](https://github.com/Alexthw46/Ars-Unity/blob/b25528adf8c0135585cd6d654582efa147e0a227/src/main/java/com/alexthw/ars_hex/malum/MalumCompat.java#L29-L46) — histórico source 5.0.4b
- [Scribing, alvo, resolver e mana — `EnchanterScythe.java#L37-L102`](https://github.com/Alexthw46/Ars-Unity/blob/b25528adf8c0135585cd6d654582efa147e0a227/src/main/java/com/alexthw/ars_hex/malum/EnchanterScythe.java#L37-L102) — histórico source 5.0.4b
- [Matriz do provider](../PERK-CAUSAL-ENGINEERING-MATRIX-5.0.4b.md)

**Clean-room:** fatos técnicos de interoperabilidade do bytecode 5.0.6, sem copiar código do provider nem implementar mecanismo paralelo.