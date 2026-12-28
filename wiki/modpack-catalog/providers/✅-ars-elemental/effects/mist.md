# MistEffect — `ars_elemental:mist`

Ars Elemental `ars_elemental-1.21.1-0.7.12.1.jar` · SHA-256 `ce7e41209140c260e9a3174bd1173a07621cd8ecf56a34b9dc4ae7b3166e60b2` · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21.

✅ `STATIC_TECHNICAL_CATALOG_ONLY` · `NO_MUTATION` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · fail-closed.

**Leitura funcional do código.** Reduz alcance de seguimento e modifica a névoa da câmera.

## Gatilho e fluxo nativo

`ModPotions.<clinit>` registra `MistEffect` em MOB_EFFECT. `EntityMistCloud.applyMist` @1–150 retorna quando `age % 20 == 0`. Nos demais casos consulta vivos na caixa inflada pelo AOE e exige distância² ≤ AOE². Mob sem o status perde o alvo. A nuvem solicita 35 ticks, amp. 0.

## Parâmetros e condições

`ModPotions.lambda$static$0` @7–21 associa FOLLOW_RANGE −0,75 ADD_MULTIPLIED_TOTAL. Em `ClientEvents.onRenderFog/onFogColor` com a câmera em portador vivo, usa esfera 0,2–8 e RGB 0,85/0,90/0,95. Essa apresentação não muda a seleção do servidor. [Nuvem](../glyphs/mist-cloud.md).

Sem uma receita homônima de item nesta entrada. A presença no registro não garante obtenção em Survival.

## Estado e interoperabilidade

O portador e a duração restante vêm da instância ativa. A origem define a duração quando o estado não fixa tempo próprio. O host conduz atualização, sincronização e expiração. Referências adicionais não são prova de restauração após mudança de dimensão. N/A cooldown, projétil e cast autônomos do status. A execução permanece no provider e no host. Valores observáveis são candidatos para desenho de perks. Sem contrato de escrita homologado, Black Arcana não replica o efeito e o RPG não concede Mastery por mera tentativa.

## Validação

[Origem, hashes e reprodução dos métodos](../ARTIFACT-CATALOG-CLOSURE-0.7.12.1.md) · [Índice](../INDEX.md). Os valores correspondem ao código distribuído. Conferir configuração e datapacks após reload. QA futura deve medir taxa de renovação, troca de alvo e distâncias no limite.
