# BubbleShieldEffect — `ars_elemental:mana_shield`

Ars Elemental `ars_elemental-1.21.1-0.7.12.1.jar` · SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21.

✅ `STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · fail-closed.

**Leitura funcional do código.** Troca mana por mitigação de dano ou bloqueio de status.

## Gatilho e fluxo nativo

`ModPotions.<clinit>` registra `BubbleShieldEffect` em MOB_EFFECT. `EffectBubbleShield.buildConfig` @20–27 define `absorption_cost` padrão 350. Em `DamageEvents.postReductionDamageTweaking` @53–307 com status, sem BYPASSES_ENCHANTMENTS, capability e D < 100.000, usar `C=max(0, absorption_cost − 0,75 × descontos para BubbleShield)` e `R=max(0,D − min(1+amp, mana/C))`. Se D−R > 0 e saldo ≥ C grava R. O débito `(D−R) × C` só é pedido se ticks pós-ataque forem diferentes de `invulnerableTime`. Saldo abaixo de C remove o efeito. Se C=0 a divisão é de ponto flutuante sem proteção específica. No desvio de capability ausente ou dano alto, WaterMage recebe fator 0,75.

## Parâmetros e condições

`statusProtect` @1–202 em efeito nocivo fora de `BUBBLE_BLACKLIST` testa `nextInt(10)==0` e saldo ≥ 2 × custo configurado. Remove metade desse limiar e pede DO_NOT_APPLY. Para efeito não nocivo MAGIC_FIRE, pede o veto diretamente. [Gatilho e duração](../glyphs/bubble-shield.md).

Sem uma receita homônima de item nesta entrada. A presença no registro não garante obtenção em Survival.

## Estado e interoperabilidade

O portador e a duração restante vêm da instância ativa. A origem define a duração quando o estado não fixa tempo próprio. O host conduz atualização, sincronização e expiração. Referências adicionais não são prova de restauração após mudança de dimensão. N/A cooldown, projétil e cast autônomos do status. A execução permanece no provider e no host. Valores observáveis são candidatos para desenho de perks. Sem contrato de escrita homologado, Black Arcana não replica o efeito e o RPG não concede Mastery por mera tentativa.

## Validação

[Origem, hashes e reprodução dos métodos](../ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md) · [Índice](../INDEX.md). Os valores correspondem ao código distribuído. Conferir configuração e datapacks após reload. QA futura deve comparar limite de saldo, C=0, ataques repetidos, bypass e lista de status.
