# LifeLinkEffect — `ars_elemental:life_link`

Ars Elemental `ars_elemental-1.21.1-0.7.12.1.jar` · SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21.

✅ `STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · fail-closed.

**Leitura funcional do código.** Compartilha dano do owner com o alvo e cura do alvo com o owner.

## Gatilho e fluxo nativo

`ModPotions.<clinit>` registra `LifeLinkEffect` em MOB_EFFECT. `EffectLifeLink` prepara `EntityCarryMEI`. `hurtForHurt(LivingDamageEvent.Pre)` ignora bypass de invulnerabilidade. Se vítima é owner com target vivo, pede `danoAtual × dmg_link` ao alvo usando a mesma fonte e grava o restante no evento. `healForHeal` faz a operação inversa quando a entidade curada é o target e o owner está vivo.

## Parâmetros e condições

As chaves `dmg_link` e `heal_link` em `EffectLifeLink.buildConfig` @12–47 têm padrão 0,5, faixa [0,1]. O restante é calculado como `valor × (1 − fração)` sem confirmar quanto o outro lado aceitou. A referência inválida pode remover o status. [Duração e aplicação](../glyphs/life-link.md).

Sem uma receita homônima de item nesta entrada. A presença no registro não garante obtenção em Survival.

## Estado e interoperabilidade

O portador e a duração restante vêm da instância ativa. A origem define a duração quando o estado não fixa tempo próprio. O host conduz atualização, sincronização e expiração. Referências adicionais não são prova de restauração após mudança de dimensão. N/A cooldown, projétil e cast autônomos do status. A execução permanece no provider e no host. Valores observáveis são candidatos para desenho de perks. Sem contrato de escrita homologado, Black Arcana não replica o efeito e o RPG não concede Mastery por mera tentativa.

## Validação

[Origem, hashes e reprodução dos métodos](../ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md) · [Índice](../INDEX.md). Os valores correspondem ao código distribuído. Conferir configuração e datapacks após reload. QA futura deve testar morte, invulnerabilidade, cura vetada e recarga com um participante ausente.
