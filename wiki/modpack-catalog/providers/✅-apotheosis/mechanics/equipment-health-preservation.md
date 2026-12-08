# Equipment Health Preservation

**✅ Contrato técnico estático — manutenção de proporção de vida no update de equipamento.**

## Identidade

Apotheosis 8.9.0, Minecraft 1.21.1, NeoForge, Java 21; release oficial `7dd7cec26830074f1745529eb8f1f533092733d0`; JAR previamente documentado SHA-1 `2d8b59070a221bcc2e3ea08b3b48cbf034b77c71`, SHA-256 `23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e`. Modlist publicada continua 8.8.0. Escopo da fonte pinada, sem presumir instalação ou paridade binária nova. `LivingEntityMixin` em LivingEntity.detectEquipmentUpdates, não é cura ativa registrada.

## Ativação, condições, parâmetros e efeito

HEAD `apoth_cacheLastHealthPct(CallbackInfo)`: somente não-jogadores, vida atual H > 0 e máxima M > 0; guarda float H/M, caso contrário null. TAIL `apoth_updateHealthPct(CallbackInfo)`: se cache não nulo, solicita `setHealth(M_novo * H/M_antigo)` e limpa cache. Exemplo 10/20 → máximo 40, solicita 20 HP; não soma 20 à vida anterior. Redução de máximo também preserva fração; não beneficia automaticamente jogadores nem ressuscita entidades que chegaram ao HEAD com H <= 0. Host setHealth faz clamp de 0 ao máximo corrente. O espelho host mostra chamada de atualização de equipamento no ramo server de tick, não apenas quando a armadura muda. Sem custo, duração, cooldown, raio, alvo externo ou fórmula de dano. Estado temporário por instância, não attachment persistido.

Também há backup de deserialização `MHFMixinLivingEntity` (MaxHealthFix), distinto: HEAD readAdditionalSaveData guarda Health NBT numérico se > máximo atual e >0; RETURN detectEquipmentUpdates solicita valor salvo se maior que vida atual e positivo, limpa cache. Não é cura periódica. Ordem efetiva entre callbacks de tail/return, outro MaxHealthFix e demais mixins não homologada; não somar seus resultados nem promover composição binária. Tier augment de spawn tem própria preservação de porcentagem documentada em [tier augments](../tier-augments/INDEX.md), não recensear novamente.

## Boundary

Interoperabilidade por alteração nativa do máximo e leitura de HP; não substituir setHealth, não aplicar cura extra ao detectar mudança de atributo. Esta ficha certifica somente a rota proporcional própria, com backup delimitado como interação, não uma composição garantida.

## Authority e limites

Contrato estático do comportamento nativo; não criar chamada paralela nem duplicar efeito. `NO_MUTATION`, fail-closed, `NOT_VERIFIED`, `NOT_TESTED`. Sem nova inspeção binária ou QA física. Reprodução e fontes em [dossiê](../EVIDENCE-8.9.0-MOB-LIFECYCLE-GEM-SMASHING.md).

## Versão declarada 8.8.0 — contrato estático ativo

LivingEntityMixin 8.8.0 blob 015a97beb28b7afc34d3afb2680d1a94f351b493 comparado a f23648b8: adição 8.9.0 limitada à injeção getAttributeValue para Player/AttributeToggles e imports; HEAD/TAIL da proporção não alterados. MHFMixinLivingEntity invariante; ambos registrados no mixin JSON 8.8.0 b8b992e6. Não importar supressão de atributo 8.9.0.

[Comparação de árvores e checkpoint](../EVIDENCE-8.8.0-8.9.0-ROSTER-RECONCILIATION.md). Fonte `e825cd9dcb9a6fff5e163659812ff32390e343a6`, SHA-1 `1e4837fcaf24fe73dba1082656736d872690b303`. Evidência `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`, histórico 8.9.0 preservado; sem QA física, NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
