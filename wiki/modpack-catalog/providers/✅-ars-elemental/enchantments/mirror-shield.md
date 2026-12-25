# Mirror_Shield — `ars_elemental:mirror_shield`

Ars Elemental `ars_elemental-1.21.1-0.7.12.1.jar` · SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21.

✅ `STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · fail-closed.

**Leitura funcional do código.** Encantamento de `data/ars_elemental/enchantment/mirror_shield.json` para `#c:tools/shield`, slot `offhand`.

## Gatilho e fluxo nativo

`ShieldEvents.onBlock` @0–268 exige impacto de EntityProjectileSpell em Player bloqueando com EnchantersShield na segunda mão. O teste é `0,25 × nível ≥ Math.random()`. Reverte a velocidade e soma (0, 0.2, 0), cancela o impacto. O predicado extra de exclusão do Homing exige nível >3, acima do máximo normal. Para ServerPlayer com mana, solicita `getResolveCost() / (2 × nível)` e cooldown `20 × nível` ticks. Não há confirmação de saldo nesse teste nem mudança explícita de dono.

## Parâmetros e condições

`onSonicImpact` @1–192 exige servidor, mesma mão e escudo, guarda aleatória, SONIC_BOOM, posição da fonte, capability e produto escalar <0 entre olhar e vetor fonte→jogador normalizado com Y zerado. `reflectSonicBoom` cancela e, com atacante, solicita sonic boom de 10 e impulso escalado por 1−resistência (horizontal 2,5 e vertical 0,5), remove 150 de mana, aplica cooldown `20 × nível` e interrompe o uso. O callback de Reactive é independente. Peso 5, bigorna 1, nível máximo 3, custos de seleção 1+10×(nível−1) e 15+15×(nível−1).

Sem uma receita homônima de item nesta entrada. A presença no registro não garante obtenção em Survival.

## Estado e interoperabilidade

O encantamento é lido da pilha via holder. Distinguir custo de seleção, efeitos no portador e eventos de combate. Sem novo cast ou projétil criado pelo registro. A execução permanece no provider e no host. Valores observáveis são candidatos para desenho de perks. Sem contrato de escrita homologado, Black Arcana não replica o efeito e o RPG não concede Mastery por mera tentativa.

## Validação

[Origem, hashes e reprodução dos métodos](../ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md) · [Índice](../INDEX.md). Os valores correspondem ao código distribuído. Conferir configuração e datapacks após reload. QA futura deve testar nível mínimo e máximo, troca de equipamento, morte, holder ausente e duplicidade de eventos.
