# Timekeeping

> **Autoridade ativa — Apotheosis 8.8.0 (modlist #030).** Certificado estático de fonte pinada, SHA-1 histórico `1e4837fcaf24fe73dba1082656736d872690b303`, sem nova equivalência binária. 8.8.0: somente helmet/chestplate; shield e mudanças de sincronização AA 2.11.0 pertencem à comparação histórica 8.9.0. Usar a seção de identidade e os parâmetros 8.8.0 abaixo. [Reconciliação e consumidores](../../../EVIDENCE-8.8.0-8.9.0-ROSTER-RECONCILIATION.md). NO_MUTATION / NOT_VERIFIED / NOT_TESTED.

**Histórico — contrato técnico estático da 8.9.0, JAR físico anteriormente auditado.**

## Histórico diferencial da versão 8.9.0 (04/12/2026)

Registry apotheosis:affix, ID apotheosis:armor/attribute/timekeeping, codec apotheosis:attribute. JAR Apotheosis-1.21.1-8.9.0.jar, SHA-1 2d8b59070a221bcc2e3ea08b3b48cbf034b77c71, SHA-256 23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e; MC 1.21.1 / NeoForge 21.1.250 / Java 21. JSON SHA-256 atual 6e0983f9a05f08f6528bbc3d874921eadba2af9c417b562674cd203897d29691, histórico 7ca149ef57417b2989d316bc5758bb8cacc9004384e740ffba13aa69639c963f. JSON alterado: somente inclusão de shield; categorias atuais: helmet, chestplate, shield. As magnitudes históricas permanecem. Atributo apothic_attributes:cooldown_reduction, operação add_value, categorias apotheosis:helmet, apotheosis:chestplate, apotheosis:shield. Raridades e magnitudes declaradas: {"apotheosis:epic": {"max": 0.075, "min": 0.05, "step": 0.005}, "apotheosis:mythic": {"max": 0.1, "min": 0.05, "step": 0.005}, "apotheosis:rare": {"max": 0.05, "min": 0.01, "step": 0.005}}. Pesos/exclusões: {"affix_type": "stat", "exclusive_set": [], "weights": {"quality": 0.1, "weight": 25}}.

Mudança de JSON: adiciona categoria apotheosis:shield aos helmets/chestplate; grupos HEAD, CHEST e HAND (mão principal ou secundária). Magnitudes, raridades, peso, operação e exclusividade inalterados. AA COOLDOWN_REDUCTION base 0, faixa [-10,0.95], sync. AbilityCooldowns.applyCDR preserva B<=0; senão S=B*(1-cdr), retorna 1 se S<1, caso contrário Math.round(S) convertido a int. isOnCooldown/getRemaining recalculam pela leitura viva e timestamp, inclusive mudanças do equipamento; igualdade lastApplied+cooldown>=now ainda bloqueia com restante 0. startCooldown/clear agora chamam setData após mutar tracker; ALObjects.Attachments.COOLDOWNS serializa CODEC, sync com STREAM_CODEC e predicado sempre true, copyOnDeath. Correção frente ao histórico 2.10.1: não afirmar ausência de sync cliente na 2.11.0. API de cooldown nativa não torna todos os cooldowns de outros mods elegíveis.

Aquisição, composição, filtros, nível, persistência de stack, mudança do produtor Malice e grupos de slot demonstrados no [dossiê diferencial físico](../../../EVIDENCE-8.8.0-8.9.0-AFFIX-DELTA.md). Contrato de versão atual limitado a JARs stock e consumidores demonstrados; não há custo/cooldown próprio, alvo externo, projétil, AOE ou novo cast. Pontos observáveis de integração não autorizam hooks mutadores. SHA_EXACT_BINARY_BEHAVIOR / STATIC_TECHNICAL_CATALOG_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED. Configuração efetivamente carregada, datapacks externos e coexistência em jogo não testados.

## Contrato ativo — versão declarada 8.8.0

As seções seguintes conservam a certificação anterior de fonte pinada e suas limitações, sem atribuir afirmações específicas das dependências antigas à versão 8.9.0. Em caso de divergência, prevalece a seção atual acima.


**✅ Contrato técnico estático — fonte da versão exata, sem paridade binária comprovada** · Apotheosis 8.8.0

Aumenta redução de cooldowns que usam AbilityCooldowns; não reduz automaticamente cooldowns de outros mods.

## Identidade e proveniência

- Registry dinâmico `apotheosis:affix`; entrada `apotheosis:armor/attribute/timekeeping`; codec `apotheosis:attribute`; tipo `stat`.
- Provider `apotheosis`, JAR `Apotheosis-1.21.1-8.8.0.jar`, Minecraft 1.21.1 / NeoForge / Java 21; SHA-1 físico historicamente registrado `1e4837fcaf24fe73dba1082656736d872690b303`. JAR não relido nesta sessão.
- [timekeeping.json](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/affixes/armor/attribute/timekeeping.json), Git blob `7369c222b080c76627eda3c1f5fb79dba23143c2`; fonte oficial fixada à release `e825cd9dcb9a6fff5e163659812ff32390e343a6`. Não equivale a prova do JAR nem configuração/datapack efetivo. [Contrato compartilhado](../../../ARMOR-ATTRIBUTE-AFFIXES-8.8.0.md).

## Parâmetros e escalonamento

- Atributo `apothic_attributes:cooldown_reduction`; operação `add_value` (soma absoluta). Magnitude do modificador não é resultado final do atributo.
- Categorias: `apotheosis:helmet`, `apotheosis:chestplate`; raridade ausente na tabela é inelegível.
- Todos os tiers: peso base 25, qualidade 0,1; exclusividade declarada vazia. Peso efetivo = max(0, peso + Math.round(sorte × qualidade)); exclusividade é checada nos dois sentidos durante seleção.
- Geração normal por nextFloat em [0,1); estado persistido admite [0,2]. StepFunction não faz clamp em 1. Tabela deriva da fórmula float32, arredondada na apresentação, não execução do JAR.

| Raridade | Definição (min → max / passo) | L=0 | L=0,5 | L=1 | L=2 |
|---|---|---:|---:|---:|---:|
| common | — | — | — | — | — |
| uncommon | — | — | — | — | — |
| rare | 0.01 → 0.05; passo 0.005 | 0.01 | 0.03 | 0.05 | 0.09 |
| epic | 0.05 → 0.075; passo 0.005 | 0.05 | 0.065 | 0.075 | 0.1 |
| mythic | 0.05 → 0.1; passo 0.005 | 0.05 | 0.075 | 0.1 | 0.15 |

## Ativação, estado e integração

Afixo passivo do item. LootRule.AffixLootRule.execute seleciona pool compatível ponderado e guarda nível em `apotheosis:affixes`; raridade em `apotheosis:rarity`. AffixHelper.getAffixesImpl rejeita stack vazia, raridade/afixo não ligados e categoria/raridade incompatível. AdventureEvents.affixModifiers(StackAttributeModifiersEvent) entrega stack ao pipeline de gemas e afixos; AffixInstance.addModifiers delega a AttributeAffix.addModifiers, ModifierInst.build cria AttributeModifier e envia ao grupo de slot. Alvo é portador do equipamento elegível. ID incorpora afixo/grupo de slot; host rejeita duplicata atributo+ID. Sem mana, carga, custo de ativação, alvo externo, projétil, AOE, duração ou cooldown de cast próprios. Aquisição/reforja/augment pertence ao sistema de loot/workstations. Nível/raridade persistem na stack; não há owner de dano independente criado pelo afixo. Dados efetivos podem mudar com reload/datapack.

## Consumidor confirmado — Apothic Attributes 2.10.1
[ALObjects.Attributes.COOLDOWN_REDUCTION](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/api/ALObjects.java) registra base 0, mínimo −10, máximo 0,95, sincronizável. [AbilityCooldowns.applyCDR(LivingEntity,int): int](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/api/AbilityCooldowns.java) preserva B≤0; para B>0, S=B×(1−cdr), retorna 1 se S<1, senão Math.round(S) convertido a int. O atributo é lido na consulta, não armazenado como duração pelo afixo. Exemplo B=100 ticks e cdr=0,05: aproximadamente 95 ticks. [CooldownTracker](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/api/CooldownTracker.java) armazena timestamp por ResourceLocation; isOnCooldown testa lastApplied + cooldownTicks ≥ gameTime; getRemaining retorna max(0,diferença). Na igualdade pode reportar 0 restante e ainda estar em cooldown. startCooldown grava gameTime; clear remove; prune descarta entradas após 288.000 ticks (4 h). API documentada server-side; estado por entidade, copy-on-death e sem sync cliente conforme contrato declarado. Não cria cooldown, carga ou recurso por si só. Não supor que cooldowns do Iron's ou Black Arcana usem a API.

## Validação

[Contrato compartilhado](../../../ARMOR-ATTRIBUTE-AFFIXES-8.8.0.md) contém revisões, localizadores e algoritmo reproduzível. `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY`; `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`. Não implica configuração efetiva, paridade binária ou autorização de integração.
