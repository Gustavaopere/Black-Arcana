# Runebreaking

> **Histórico — não aplicável à versão 8.8.0 declarada.** HISTÓRICO 8.9.0 — objeto exclusivo da versão posterior, ausente na 8.8.0 declarada pela modlist. Não utilizar como contrato ativo 8.8.0.

**✅ Contrato técnico estático — Apotheosis 8.9.0, JAR físico.**

## Identidade e proveniência

ID apotheosis:weapon/attribute/runebreaking; codec apotheosis:attribute; affix_type stat; Minecraft 1.21.1; JAR Apotheosis-1.21.1-8.9.0.jar, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e. Recurso data/apotheosis/affixes/weapon/attribute/runebreaking.json, SHA-256 1a48c64e2396f6faa43086dac2f56bcd93c7add93bf31c52232ac91e9a384bcc. [Dossiê físico](../../../EVIDENCE-8.9.0-PHYSICAL-DRIFT.md). Divergência da modlist 8.8.0; sem promoção de certificados antigos.

## Ativação, parâmetros e efeito

Passivo de arma que acrescenta apothic_attributes:prot_pierce por ADD_VALUE. Categorias apotheosis:melee_weapon, apotheosis:trident, apotheosis:bow; peso/qualidade {"quality": 0.1, "weight": 25}; exclusões vazias. Magnitudes declaradas, não valores finais.

| Raridade | Mínimo | Máximo | Step |
|---|---:|---:|---:|
| apotheosis:rare | 4.0 | 8.0 | 0.5 |
| apotheosis:epic | 5.0 | 10.0 | 0.5 |
| apotheosis:mythic | 5.0 | 12.0 | 0.5 |

## Consumidores, targeting e integração

AttributeAffix.addModifiers solicita modificador ao StackAttributeModifiersEvent conforme grupo de slots. ALCombatRules.getDamageAfterProtection usa source.getEntity() LivingEntity e lê atributo vivo: subtrai p dos pontos de proteção residuais, se p>0.001, após shred percentual. Pontos residuais <=0 retornam D, senão D*getProtDamageReduction(P), default 1-min(0.025*P,0.85), expressão custom possível. Ver offsets no dossiê. Não altera pontos armazenados nem cria dano, projétil ou AOE; cast/mana/cooldown próprio N/A. Atribuição via entidade responsável do DamageSource, não necessariamente snapshot da arma. Não presumir aplicação a bypass ou dano final.

## Validação e pendências

JSON e bytecode físico de Apotheosis e AA 2.11.0 inspecionados. ModifierInst.build usa makeUniqueId(), StepFunction.get(level) e operação armazenada; fórmula do consumidor físico no complemento do dossiê. prot_pierce: base 0, faixa declarada [0,34], RangedAttribute syncable. Redirect require=1 verificado em LivingEntity.getDamageAfterMagicAbsorb(DamageSource,float). Produtor dos steps/nível, grupos de slots, host e bypass tags/config são demonstrados no fechamento abaixo. Pontos observáveis: AttributeAffix.addModifiers, ModifierInst.build, ALCombatRules.getDamageAfterProtection; nenhum hook homologado. NO_MUTATION / fail-closed / NOT_VERIFIED / NOT_TESTED.

## Fechamento estático individual (NeoForge 21.1.250 / Java 21)

4–8 / 5–10 / 5–12 para Rare/Epic/Mythic; N=8/10/14; L=2 nominal 12/15/19. Magnitude min + int(N*(L+0.5/N))*step, N=Math.round((max-min)/step), aritmética float; L persistível [0,2], sorteio inicial nextFloat via LootRule.AffixLootRule, não extrapolar a rolagem inicial até 2. BOW usa HAND (mão principal ou secundária); tridente/melee MAINHAND. Modificador ADD_VALUE solicitado pelo evento, deduplicado por atributo+ID, não garante soma de duas stacks. AffixHelper.getAffixesImpl valida categoria/raridade, holder e lê nível do componente. Host LivingEntity.getDamageAfterMagicAbsorb retorna antes da etapa quando BYPASSES_EFFECTS/BYPASSES_ENCHANTMENTS, dano <=0 ou P<=0; resistência é anterior. Callsite 237 é o Redirect do AA. Fórmula padrão também encontrada no arquivo de configuração físico. Dano recebido após outros eventos não inferido. Sem nova fonte de dano, custo, duração ou cooldown. Persistência: componente ItemAffixes e raridade, leitura viva do atributo do responsável no cálculo, não snapshot. Pontos de intervenção observáveis, sem implementação.

[Fechamento causal, hashes e reprodução](../../../EVIDENCE-8.9.0-PHYSICAL-DRIFT.md). SHA_EXACT_BINARY_BEHAVIOR / STATIC_TECHNICAL_CATALOG_ONLY. Datapacks externos, mixins concorrentes e QA física não verificados.
