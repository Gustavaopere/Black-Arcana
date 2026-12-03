# Retreating

**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

## Identidade e proveniência

Registry dinâmico apotheosis:affix; ID apotheosis:shield/retreating; codec apotheosis:retreating; tipo ability; categorias apotheosis:shield. Peso 25 qualidade .1; exclusive_set vazio. [retreating.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/shield/retreating.json); blob Git SHA-1 `aa80141edb0676d555d943ea67f066fdc3cc8fc1`. Apotheosis-1.21.1-8.8.0.jar, modlist física histórica 22/09/2026 #30 SHA-1 1e4837fcaf24fe73dba1082656736d872690b303 (dossiê atual RPG Skill Tree consultado); JAR não relido. Minecraft 1.21.1 / Java 21 / NeoForge 21.1.250; Apothic Attributes 2.10.1 SHA-1 histórico 6a6b84d09801621df5cc2c8a68f35bd93a6cda0f; Placebo 9.9.2. Fonte stock pinada, sem paridade binária/configuração física. [Dossiê](../../../SHEARS-SHIELD-WEAPON-AFFIXES-8.8.0.md).

## Ativação, efeitos e targeting

Pipeline LivingShieldBlockEvent conforme dossiê, sem exigir bloqueio confirmado no listener do provider. [RetreatingAffix.java](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/main/java/dev/shadowsoffire/apotheosis/affix/effect/RetreatingAffix.java) onShieldBlock(AffixInstance,LivingEntity,DamageSource,float):float testa source.getEntity()!=null e distância quadrada <=9 (3 blocos entre entidades), não directEntity. V=look do defensor, substitui deltaMovement por (-Vx,.25,-Vz), seta hurtMarked=true e onGround=false. Magnitude horizontal depende de pitch (até 1 bloco/tick inicial), não normaliza plano, não desloca necessariamente para longe da posição do atacante; oposto ao olhar. Não é teleport, não usa knockback() nem consulta resistência a knockback nessa operação. Movimento e colisão subsequentes do host; hurtMarked sinaliza alteração, sem promessa de resultado de rede/posição. Sem dano próprio, CD ou RNG, independente de nível; retorna amount inalterado.

## Parâmetros e escalonamento

Elegibilidade, sem escalonamento.

| Raridade | Definição stock | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---|---|---|---|
| epic | eligible | elegível | elegível | elegível | elegível |
| mythic | eligible | elegível | elegível | elegível | elegível |

Raridades não listadas inelegíveis. L=2 diagnóstico de domínio persistido, não rolagem normal. 20 ticks = 1 s nominal. 
Sem mana ou consumo adicional próprio; custos nativos mantidos. Sem AOE própria nem novo cast; alcance nativo salvo gate de distância descrito. Dano, cura, projétil ou summon próprios N/A quando não previstos pelo comportamento acima.

## Integração e validação

Contrato stock em fonte; parâmetros observáveis para futura perk, sem autorização de mutação. Preservar o pipeline do provider, distinguir efeito solicitado de efetivo. Configuração/datapacks físicos e paridade source/JAR não verificados. PINNED_SOURCE_WITH_RELEASE_SHA_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. [Evidências e limites](../../../SHEARS-SHIELD-WEAPON-AFFIXES-8.8.0.md).
