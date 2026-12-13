# Ashen Circlet

Nome oficial em `assets/apprenticecodex/lang/en_us.json`. **Leitura funcional** — Melhora a reserva e a regeneração de mana com penalidade ao ataque físico.

## Identidade

Acessório de Apprentice's Codex (`apprenticecodex`), [ItemRegistry](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/registry/ItemRegistry.java) `ASHEN_CIRCLET` → `apprenticecodex:ashen_circlet`. Encaixe declarado em `data/curios/tags/item/head.json`. O inventário Curios (#211) decide a aceitação conforme os slots e as tags carregadas.

Modlist #038 · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`. API mágica de referência — Iron's Spells 'n Spellbooks 3.16.4.

## Ativação e condições

Curios consulta os modificadores ao equipar e retira a contribuição ao desfazer o vínculo. `canEquipFromUse` permite a tentativa pela mão. A instância padrão, o tick de inventário e a descrição inicializam um recipiente Iron's ausente com `ISpellContainer.create(1, true, true)`. Preserva um recipiente já presente. Guardar uma magia não dispara conjuração por si só.

## Efeitos e parâmetros

O vetor fixo `CIRCLET_ATTRIBUTES` entrega `MAX_MANA +100` em ADD_VALUE, `MANA_REGEN +0,20` e `ATTACK_DAMAGE −0,20` em ADD_MULTIPLIED_BASE. A última dupla afeta a base de cada atributo. A primeira operação eleva a capacidade sem conceder 100 pontos atuais. A API de atributos agrega as demais fontes e aplica seus limites. Não há rolagem nem escalonamento próprio.

## Autoria, estado e rede

O portador recebe os modificadores. `AbstractCircletItem` inclui a base de `ICurioItem` e usa namespace e caminho do slot unidos com sublinhado, trocando barras por sublinhados, para criar identificadores. A magia persiste no componente do stack, os atributos acompanham o equipamento via Curios e a entidade. Sem relógio ou pacote próprio. Nível, custo de mana, recarga e alvo espacial são N/A para a contribuição passiva.

## Evidência causal

Classes sob `jp.aquafactory.apprenticecodex`. Intervalos de instruções por método em `javap -c -p -s` do JAR e fontes da revisão correspondente.

- [AshenCirclet](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/circlets/AshenCirclet.java) — `static {}` @0–64.
- [AbstractCircletItem](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/circlets/AbstractCircletItem.java) — `initializeSpellContainer(ItemStack)` @0–22, `getAttributeModifiers(SlotContext, ResourceLocation, ItemStack)` @0–109.

## Interoperabilidade e validação

O callback de Curios é a API. Uma perk de reserva seria hipótese sobre a contribuição de `AttributeContainer.createModifier`, com risco de duplicar o slot ao recalcular. Mastery deve ignorar consultas de atributo e contar apenas a ação mágica aceita pela origem apropriada. Black Arcana define a política, RPG Skill Tree registra progressão e Enshrouded apresenta o resultado. A decisão nativa permanece com os provedores.

[Procedimento de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md) · [Manifesto de evidência](../EXACT-1.0.1.1-N2-EVIDENCE.json). Contrato estático N2 por inspeção de bytecode e recursos. **NÃO VERIFICADO** em jogo, incluindo configuração efetiva, datapacks e execução de GameTests. Na QA de servidor e cliente, conferir mana atual e máxima antes e depois de equipar, combinar modificadores e recarregar com magia inscrita.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
