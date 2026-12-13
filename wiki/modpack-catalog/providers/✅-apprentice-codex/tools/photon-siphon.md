# Photon Siphon

✅ Contrato técnico estático concluído · N2 · `STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`

## Identidade

Item `apprenticecodex:photon_siphon` de Apprentice's Codex 1.0.1.1 (#038). Nome oficial em `assets/apprenticecodex/lang/en_us.json`, chave `item.apprenticecodex.photon_siphon`. **Interpretação funcional** — Foco de mão secundária com bônus de regeneração e uma posição de magia.

Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`.

## Ativação e aceitação

`AbstractOffhandMagicItem.initializeSpellContainer` inicializa stacks sem contêiner com [Mana Charge](../holy/mana-charge.md) I se habilitada. `getDefaultAttributeModifiers` usa `buildBaseOffhandModifiers` e os encantamentos de atributo do stack. A aplicação requer OFFHAND. A magia continua sujeita às condições próprias de Iron’s.

## Efeitos, custos e parâmetros

Stack unitário raro resistente ao fogo, encantabilidade 15. MANA_REGEN +1,0 ADD_MULTIPLIED_BASE no portador. O ganho efetivo por tick continua com o consumidor de Iron’s e regras de combate. Alvo externo, dano, cooldown, área e custo de mana próprios do bônus são N/A. `repairWorkbenchLegacyLockedSpellIfNeeded` permite reparar o slot 0 legado de outra magia travada. Se inserir a mesma magia e nível sem trava funcionar, substitui o contêiner inteiro por uma posição com roda habilitada.

## Autoria, estado e sincronização

`ISpellContainer` persiste no item. `PhotonSiphonCombatStateSyncEvent` lê CombatTracker no servidor e envia `SyncPhotonSiphonCombatStatePacket` no login, respawn e mudança por tick. O cache por UUID é limpo no logout. Esse sinal visual não altera o modificador de regeneração.

## Interoperabilidade

Uma perk de recuperação teria de observar MANA_REGEN efetivo e as restrições do consumidor. Mastery apenas na execução de uma magia, sem contar atualização do estado de combate. A proposta é hipotética. O provider mantém a decisão nativa. Black Arcana define a política de perks e Mastery, RPG Skill Tree cuida da progressão e Enshrouded da apresentação. Sem integração mutadora homologada.

## Evidências e validação

[Classe do item na revisão de referência](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/offhand/PhotonSiphon.java) · `registry.ItemRegistry.<clinit>` BCI 2041–2052 para `PHOTON_SIPHON`. Reproduzir com `javap -c -p -s` em `jp.aquafactory.apprenticecodex.item.offhand.PhotonSiphon` e nos consumidores indicados, seguindo [escopo e comandos](../EXACT-1.0.1.1-N2-SCOPE.md) e [hashes](../EXACT-1.0.1.1-N2-EVIDENCE.json).

- `PhotonSiphon` · `PhotonSiphon()` · BCI 0–54
- `PhotonSiphon` · `boolean repairWorkbenchLegacyLockedSpellIfNeeded(ItemStack)` · BCI 0–124
- `AbstractOffhandMagicItem` · `ItemAttributeModifiers buildBaseOffhandModifiers()` · BCI 0–119
- `PhotonSiphonCombatStateSyncEvent` · `void onPlayerTick(PlayerTickEvent$Post)` · BCI 0–38

Execução no pack, configuração efetiva e QA física — **NÃO VERIFICADO**. Em servidor com cliente, testar combate, mão principal, troca de item, outro bônus e contêiner antigo.
