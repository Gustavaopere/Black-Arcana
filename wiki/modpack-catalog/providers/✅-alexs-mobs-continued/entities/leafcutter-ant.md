# Leafcutter Ant

**Estado:** ⚠️ PARTIAL / SHA_EXACT_BINARY_BEHAVIOR — contrato N2 não concluído.

## Identidade e proveniência

Alex's Mobs Continued 2.1.13, mod ID alexsmobs, Minecraft 1.21.1 NeoForge/Java21; modlist #021 `alexsmobs-2.1.13-neoforge+1.21.1.jar`, 27452738 bytes, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`. AMEntityRegistry.<clinit> Code `a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7`. Não transportar 2.3.0. Registry `alexsmobs:leafcutter_ant` @984–995 / bootstrap251; EntityLeafcutterAnt SHA-256 `a9af6ad26f22305e4c22415f897c5f33090f06c6206ef2a90ba98959ce058fb4`.

## Contrato causal observado e lacunas

`mobInteract` Code `b1abfccdab73dd4c25bc8b1b3dd3f9cd7667d314ec0de48ec504111b35f57923`: após Animal.mobInteract, se !=SUCCESS e item LEAFCUTTER_ANT_FOODSTUFFS, queen e haveBabyCooldown==0 → 1+nextInt(1)=1 filha (mesma registry), pacifyAllNearby, copia posição, age=-24000, servidor emite evento18 e tenta addFreshEntity (bool ignorado); shrink1 salvo creative; cooldown24000, setBaby(false). Ramo alternativo pacifica, shrink1 salvo creative, evento48, heal3. Ambos SUCCESS. Não replicar spawn, pacificação ou débito; helper pacifyAllNearby requer corpo.
`doHurtTarget` Code `ca06426dbe15db6ea1e77a1918a2f8d24f3090c5e15869d6d42866a8bed48fcb` seta ANIMATION_BITE e retorna true, sem hurt direto. Tick @618–705 target não nulo, distância < target.bbWidth+self.bbWidth+1, LOS, BITE tick6 → hurt(mobAttack(self), float(int(ATTACK_DAMAGE efetivo))), bool ignorado. Gate de lado completo pendente.
`LeafcutterAntAIForageLeaves` SHA `7bf3c1cbdf0813ddc646a416f1241e6cdd5334b0adf268ee4a6be7493343dddd`; canUse Code `c2621a40853afc03b8bf5cf2fe9dd23d74583b9975163435a68d092d3f0394b3`: !baby, !hasLeaf, !queen, super; target via tag LEAFCUTTER_ANT_BREAKABLES. breakLeaves Code `d234d54bfe54711fa4935b806625a00509f728fa28f97e540a6a68ea87988fae`: tag e AMPlatform.mobGriefing → destroyBlock(pos,false), se nextFloat()>AMConfig.leafcutterAntBreakLeavesChance tenta restaurar estado original via setBlockAndUpdate; ambos bool ignorados. Não assumir sucesso do bloco ou quantidade de drop. A raiz própria de reprodução/pacificação/forrageio é independente do raid Anteater; colônia compartilhada não é outro cast.
Lacunas: atributos, tags resolvidas, forrageio completo, pacifyAllNearby, hive/queen state e lifecycle, targeting, persistência. Nenhum custo mana/XP visível; item conforme ramo acima.

## Evidência e limites de interoperabilidade
[CI 48467767046](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48467767046) SUCCESS, HEAD `5eee8ec5e95042f76df5fd12dfaa0ac31203bcce`, [artifact 16364700707](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48467767046/artifacts/16364700707), ZIP SHA-256 `228e86c33eaa7afa2ffb06d129a59025b11d77a3d3c01547cb7a5353fbb05c38`, JSON SHA-256 `4e65fe9ef3fb3b7e54d7f64f52278ef2377e26da7285ad6a71b2996364b772ba`. Grupo `remaining_fauna_triage` e registry_census, digests recalculados; reprodução `docs/qa/alexsmobs_230_differential.py --interoperability-followup-output` no HEAD citado. Identidade e comportamento observados, não equivalem a fechamento N2. Sem duplicar dano, spawn, consumo ou efeito de mundo. PARTIAL / NO_MUTATION / NOT_VERIFIED / NOT_TESTED; sem certificado no ledger.
