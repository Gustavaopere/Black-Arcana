# Goety Cataclysm 1.21.1-1.8.2 — `AMETHYST_CLUSTER_FOCUS`

Estado: **✅ CATALOGADO / `COUNTED_EXACT`** pela auditoria de JAR hash-matched; **⚠️** mecânicas, valores de balanceamento, registry ID executável e QA físico continuam condicionados.

## Identidade comprovada

- **Provider dono do conteúdo:** Goety Cataclysm, mod ID `goety_cataclysm` (addon sobre Goety + L_Ender's Cataclysm).
- **Focus holder observado:** `AMETHYST_CLUSTER_FOCUS` — identificador factual de campo de Focus registrado no artefato. **Não converter automaticamente em `ResourceLocation` ou ID de spell do host**.
- **Posição na lista exata:** 4/28 (ordem editorial, não ID/ordem de carregamento).
- **Artefato instalado e auditado:** `goety_cataclysm-1.21.1-1.8.2.jar`, Minecraft 1.21.1 / NeoForge, SHA-1 físico = publisher `4e3052a082200371b36e1a88fdce05e294d82757`, CurseForge project/file `1224214 / 8518940`.
- **Registro:** um dos 28 Focus holders incondicionais no initializer auditado (0 branches, 0 referências a `GCSpellConfig` e 0 flags enable/disable-like registradas na verificação restrita).
- **Rota de aquisição atribuída:** ✅ receita `minecraft:crafting_shaped` identificada no JAR exato: `data/goety_cataclysm/recipe/focus/amethyst_cluster_focus.json`, com output `goety_cataclysm:amethyst_cluster_focus` e **0 conditions de topo**; [evidência 4/4 de crafting](../FOCUS-CRAFTING-EXACT-1.21.1-1.8.2.md). A atribuição **não depende mais de exclusão** e não prova ingredientes, unlocks ou execução Survival. A receita não se torna uma identidade mágica adicional.
- **Contagem semântica:** um dos **28 `COUNTED_EXACT` já contabilizados** do addon; esta ficha adiciona **+0 novas identidades**. A receita de aquisição não se soma novamente como um ritual independente.

## Limites da evidência

- **Classe concreta da magia, registry ID runtime, escola, efeito real, Soul Energy numérica, cast time, cooldown, alcance, targeting, dano, invocações, world safety, recipe ingredients, research e condições reais de Survival:** **NÃO VERIFICADO nesta ficha**. A denominação do holder não comprova essas mecânicas.
- **Evidência de componente:** o JAR exato comprova o Focus e a presença de aquisição em pacote. O conteúdo do modpack com configuração implantada, gameplay do cliente e servidor e interop com as demais integrações permanece **⚠️ pendente de QA físico**.
- **Rituais não-Focus:** ✅ 24/24 fichas individuais em [RITUAL-CARDS-1.21.1-1.8.2.md](../RITUAL-CARDS-1.21.1-1.8.2.md), com [48/48 recipe paths e outcomes](../RITUAL-INVENTORY-EXACT-1.21.1-1.8.2.md) hash-matched. São 10 conversões, 13 summons/thralls, 1 fabricator; nenhuma dessas 24 receitas é aquisição deste Focus.

## Autoridade e clean-room

Goety conserva Soul Energy e Focus/Staff casting, custos, ritual settlement e servant lifecycle base; Cataclysm controla os mobs/bosses base; Goety Cataclysm controla somente os Focuses/rituais/conversões do addon. Black Arcana não pode duplicar costs, efeitos, summons, recursos, hooks ou cast pipelines. Qualquer bridge futura requer contrato exato e prova causal, sob fail-closed.

A ficha contém somente identidades e limites factuais já preservados pela auditoria; **nenhum bytecode, JSON de receita, asset, tooltip ou implementação upstream** foi copiado. Licença do provider: All Rights Reserved.

**Evidência:** [README canônico](../README.md) · [auditoria hash-matched](../EXACT-1.21.1-1.8.2-ARTIFACT-AUDIT.md) · [fronteiras de integração](../INTEGRATION-RULES.md).

## 1. Identidade e proveniência

- Provider dono do conteúdo: Goety Cataclysm, mod ID `goety_cataclysm` (addon sobre Goety + L_Ender's Cataclysm).
- Versão exata do mod: 1.21.1-1.8.2; JAR: `goety_cataclysm-1.21.1-1.8.2.jar`; SHA-1 físico = publisher `4e3052a082200371b36e1a88fdce05e294d82757` (auditoria hash-matched; CurseForge project/file `1224214 / 8518940`).
- Registro: inicializador auditado com 0 branches, 0 referências a `GCSpellConfig` e 0 flags enable/disable-like registradas na verificação restrita.

- Identidade do objeto: Focus holder `AMETHYST_CLUSTER_FOCUS` — 4/28 na lista exata (ordem editorial, não ID/ordem de carregamento).

## 2. Ativação, causalidade e condições

- Receita de aquisição do Focus em `data/goety_cataclysm/recipe/focus/AMETHYST_CLUSTER_FOCUS.json` (path literal; outcome correspondente `goety_cataclysm:AMETHYST_CLUSTER_FOCUS`).
- Gatilhos/condições detalhadas (requisitos, custos, cooldown, guards, condições de cancelamento): NÃO VERIFICADO — ver seções "Identidade comprovada" / "Identidade do ritual no JAR" e "Limites da evidência" da ficha.

## 3. Efeitos primários e secundários

- Efeitos reais do Focus `AMETHYST_CLUSTER_FOCUS` (dano, cura, status, summons, alterações de mundo): NÃO VERIFICADO nesta ficha.
- Efeitos reais aplicados (dano, cura, status, summons, alterações de mundo, etc.): NÃO VERIFICADO — ver "Limites da evidência" da ficha.

## 4. Parâmetros e fórmulas exatos

- Parâmetros exatos (alcance, AOE, tipo de alvo, projéteis, duração/ticks, cooldown, custos, dano, potência, multiplicadores, escalonamento, probabilidade, unidades): NÃO VERIFICADO — ver "Limites da evidência" da ficha; ausência não fundamenta default/clamp sem evidência.

## 5. Grafo técnico e consumidores

- Registry/initializer auditado: 0 branches, 0 referências a `GCSpellConfig` e 0 flags enable/disable-like registradas na verificação restrita (0 referências = 0 callsites observáveis nesse recorte).
- Classes, métodos, fields, signatures, resources/tags, chamadas e offsets: NÃO VERIFICADO no recorte estático permitido — ver "Limites da evidência" da ficha.

## 6. Autoria, estado e persistência

- Estado do objeto: catalogado / `COUNTED_EXACT` pela auditoria de JAR hash-matched; autoria rastreável via git history do Black-Arcana repo; persistência/NBT/deserialização: NÃO VERIFICADO.

## 7. Interoperabilidade e design de perks

- Parâmetros que perks, atributos e Mastery poderiam alterar: NÃO VERIFICADO (potencial conceitual não equivale a hook confirmado).
- Pontos de extensão existentes/potenciais, authority do provider, riscos causais: ver "Autoridade e clean-room" / "Autoridade, limites e QA" da ficha; Black Arcana não pode duplicar costs, efeitos, summons, recursos, hooks ou cast pipelines; bridge futura exige contrato exato e prova causal, sob fail-closed.

## 8. Validação e pendências

- Evidências: JAR hash-matched (`4e3052a082200371b36e1a88fdce05e294d82757`), audit EXACT-1.21.1-1.8.2-ARTIFACT-AUDIT.md, RITUAL-INVENTORY-EXACT-1.21.1-1.8.2.md, FOCUS-CARDS-1.21.1-1.8.2.md.
- Pendências por design do escopo nível 2: inputs/ingredientes, custos, Soul Energy, duração, configuração, target anterior, owner, dano, persistência, registry ID executável e QA física — ver "Limites da evidência" / "NÃO VERIFICADOS individualmente" da ficha.
