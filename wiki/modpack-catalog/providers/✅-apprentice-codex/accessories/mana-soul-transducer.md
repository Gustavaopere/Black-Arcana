# Mana-Soul Transducer

Nome oficial em `assets/apprenticecodex/lang/en_us.json`. **Leitura funcional** — Transfere atributos de conjuração para cajados de Malum e oferece Soul Conversion na seleção.

## Identidade

Acessório de Apprentice's Codex (`apprenticecodex`), [ItemRegistry](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/registry/ItemRegistry.java) `MANA_SOUL_TRANSDUCER` → `apprenticecodex:mana_soul_transducer`. Encaixe declarado em `data/curios/tags/item/charm.json`. O inventário Curios (#211) decide a aceitação conforme os slots e as tags carregadas.

Modlist #038 · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`. API mágica de referência — Iron's Spells 'n Spellbooks 3.16.4.

## Ativação e condições

A cada `PlayerTickEvent.Post` do servidor e nas trocas pertinentes em `CurioChangeEvent`, verifica presença do acessório e de Malum (#389, 1.8.2 declarado). Uma ou mais cópias ativam o mesmo par de modificadores. Sem Malum a ponte não escreve. Sem o acessório, a ponte carregada pede remoção.

## Efeitos e parâmetros

Ambas as taxas de `ManaSoulTransducerServerConfig` valem 0,8 em [0, 1]. Para `x=max(1, CAST_TIME_REDUCTION)`, f(x)=x até 1,5 e `2 − 0,25/(x − 1)` acima. Em `CHARGE_DURATION` de Malum, ADD_MULTIPLIED_TOTAL recebe `−castTimeReductionTransferRate × max(0, f(x) − 1)`. Em `CHARGE_RECOVERY_RATE`, ADD_MULTIPLIED_BASE recebe `cooldownReductionTransferRate × max(0, COOLDOWN_REDUCTION − 1)`. Atributo ausente é ignorado e valor zero remove o modificador. Não consome mana por tick.

`SpellSelectionEvent` acrescenta [Soul Conversion](../eldritch/soul-conversion.md) de nível 1, posição 0, se habilitada, equipada a peça e vazio o slot `spellbook_apprenticecodex_mana_soul_transducer`. A magia verifica jogador, Malum, equipamento, dívida de carga positiva e habilitação. A recuperação completa redefine `STAFF_ABILITIES` para dois zeros e sincroniza. Custo e recarga são da magia. Alvo espacial N/A para a transferência pessoal.

## Autoria, estado e rede

Modificadores transitórios `apprenticecodex:mana_soul_transducer_duration` e `apprenticecodex:mana_soul_transducer_recovery` só são recriados quando valor ou operação mudam. `SyncManaSoulTransducerConfigPacket` informa os coeficientes ao cliente. Trocar o equipamento envia `EquipmentChangedPacket` e retirar a última peça cancela Soul Conversion em curso via `serverSideCancelCast`.

## Evidência causal

Classes sob `jp.aquafactory.apprenticecodex`. Intervalos de instruções por método em `javap -c -p -s` do JAR e fontes da revisão correspondente.

- [ManaSoulTransducerEvents](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/manasoultransducer/ManaSoulTransducerEvents.java) — `updateAttributes(ServerPlayer)` @0–71, `onSelection(SpellSelectionManager$SpellSelectionEvent)` @0–62, `onEquipmentChanged(CurioChangeEvent)` @0–120.
- [ManaSoulTransducerLogic](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/curios/manasoultransducer/ManaSoulTransducerLogic.java) — `durationModifier(double, double)` @0–17, `recoveryModifier(double, double)` @0–9.
- [ManaSoulTransducerServerConfig](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/config/item/ManaSoulTransducerServerConfig.java) — `define(ModConfigSpec$Builder)` @0–55.
- [MalumStaffChargeBridgeImpl](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/compat/malum/MalumStaffChargeBridgeImpl.java) — `updateAttributes(ServerPlayer, double, double)` @0–34, `update(AttributeInstance, ResourceLocation, double, AttributeModifier$Operation)` @0–65.
- [SoulConversion](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/spell/soulconversion/SoulConversion.java) — `failureKey(LivingEntity)` @0–47.

## Interoperabilidade e validação

Os eventos de seleção e equipamento são reais. Uma perk de recuperação sobre `recoveryModifier` atingiria os cajados que usam o atributo. Mastery conta uma conversão efetiva por conjuração e jogador, sem crédito por atualizar atributos. Black Arcana define a política, RPG Skill Tree registra progressão e Enshrouded apresenta o resultado. A decisão nativa permanece com os provedores.

[Procedimento de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md) · [Manifesto de evidência](../EXACT-1.0.1.1-N2-EVIDENCE.json). Contrato estático N2 por inspeção de bytecode e recursos. **NÃO VERIFICADO** em jogo, incluindo configuração efetiva, datapacks e execução de GameTests. Na QA de servidor e cliente, comparar atributos no limiar 1,5, retirar o último acessório durante a conjuração e verificar dívida e seleção ao reconectar.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
