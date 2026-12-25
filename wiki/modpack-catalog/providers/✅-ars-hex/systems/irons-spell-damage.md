# Dano de Ars e escolas de Iron’s — Ars Hex Unity 5.0.4b

✅ **Sistema `ISSCompat.damageTweaksArs(SpellDamageEvent.Pre)`** · `ars_hex` · `ars_hex-1.21.1-5.0.4b.jar` · SHA-1 `2354710ea312e2a6e0fbc3eb2dbafb8e06f10cf4` · Minecraft 1.21.1, NeoForge 21.1.250, Java 21.

Descrição técnica própria. [Manifesto de classes e dados](../EXACT-5.0.4b-N2-EVIDENCE.json) · [Reprodução e dependências](../README.md) · [Registros](../REGISTRIES.md). Classe de referência `com/alexthw/ars_hex/iss/ISSCompat.class`, SHA-256 `b40d5e0432067a267c47bc5f94550d5d6884f83241d2812a794693a505579a31`. Offsets decimais de `javap -p -c` antes das transformações do modpack.

## Inscrição e seleção

`ArsHex.<init>` @113–149, `BootstrapMethods` #5, exige `irons_spellbooks` e inscreve o listener no barramento NeoForge. `setup` @42–59 agenda `ISSCompat.postInit`. O mapa @0–109 associa Earth a Nature, Fire a Fire, Water a Ice, Air a Lightning e Conjuration a Evocation. Não há ID de glifo ou item deste sistema.

`damageTweaksArs` @1–49 exige alvo `LivingEntity` e índice do contexto positivo. Usa `context.getSpell().get(currentIndex − 1).spellSchools`. A classe não adquire outro alvo e não impõe filtro de distância, equipe, área, probabilidade ou cooldown. Não há guarda explícita de lado nesse método. O servidor mantém a decisão de dano no consumidor do evento de Ars. Uma parte sem escola mapeada ainda pode passar pelo cálculo geral.

## Fórmula

1. @54–163 visita cada entrada mapeada na ordem da lista. Para valor atual D em float, grava `D × float(1 + P × S − R)`. P é `SchoolType.getPowerFor(event.caster)`, R é `getResistanceFor(target)` e S o campo `IronsSchoolDamageBonusScaling`. Os getters em Iron’s 3.16.4 @1–26 usam o atributo da entidade ou 1 quando ausente. `AttributeRegistry.lambda$newPowerAttribute$11` e `lambda$newResistanceAttribute$10` registram base 1 e faixa [−100, 100]. O cálculo aqui não chama `DamageSources.getResist` ou o soft cap de Iron’s.
2. Cada passagem lê o resultado da anterior. Exemplo com S = 1, D = 10 e pares (P,R) iguais a (1,2 e 1,0) e (1,0 e 1,1), o resultado nominal é 10,8. Não há clamp local. Uma escola sem par é ignorada.
3. @166–223 com `IronsDamageBonusMerge=true` multiplica o resultado por `float(1 + float(SPELL_POWER do alvo) × G)`. A leitura @185–192 usa a vítima. G é `IronsDamageBonusScaling`. A condição padrão é falsa. [Os campos G e S compartilham a chave persistida](../SYSTEMS.md).
4. Em `IDamageEffect.attemptDamage` @110–219 o host relê o evento após o barramento. Valor não positivo ou cancelamento impede o pedido de dano. O Post de Ars só segue se `hurt` aceitou. O `DamageType` original e a autoria não são substituídos por esse listener.

**Interoperabilidade e teste pendente.** N/A para custo independente, estado salvo do alvo ou projétil. O cast original mantém seus recursos e filtros. Registrar a escola anterior, a ordem dos listeners, caster e vítima com atributos distintos, S/G reais e resultado final. Uma transmutação futura que altere escolas deve considerar tanto os fatores sequenciais quanto as [tags da fonte](damage-tags.md). Não reaplicar poder de Iron’s no Black Arcana.


**Escopo** — `STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED`. Black Arcana preserva um único processamento no servidor. RPG Skill Tree e Enshrouded não devem atribuir progressão, custo ou perigo a um callback sem confirmar sua origem e resultado. Manter a integração desativada se faltar o contrato.
