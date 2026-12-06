# Broken Shield

**⚠️ Contrato técnico parcial — Alshanex 5.1.**

## Identidade e proveniência

`alshanex_familiars:broken_shield`, ItemRegistry.<clinit> @385; stack 1; FAMILIAR_CONSUMABLE BLOCKING tier 1. Superclasse `net/minecraft/world/item/Item`. Minecraft 1.21.1, NeoForge, Java 21; [publisher pinado](../PUBLISHER-5.1-INVENTORY.md); identidade física instalada não verificada.

## Ativação, efeitos, parâmetros e limites

Interação do dono via mobInteract e consumidor FamiliarsLib. C'=min(C+1,1); C≥1 rejeitado; shrink(1) no sucesso. canFamiliarBlock consulta BLOCKING>0 (code SHA-256 `9ad6390744d2994a82f65d3a34bbbfdab272a7c10f71a4c720780236d351b228`). Isso habilita uma capacidade, não comprova probabilidade de bloquear ataque. Falta consumidor de dano. [Parâmetros comuns](../EXACT-5.1-CONSUMABLE-PARAMETERS.md). Não atribuir Mastery à mera tentativa ou alteração de estado.

## Aquisição

Receita shrinking de shield; aquisição adicional em origin_island.

- `data/alshanex_familiars/recipe/shrinking/broken_shield.json` SHA-256 `5774664d1752b22e5afac0b0d60330021cdfc0cdc58280fc5638d48dbb6f5e14`.
- `data/alshanex_familiars/loot_table/archaeology/origin_island.json` SHA-256 `1474563e44e6da436670ae701ed5a2f03fc4559e696b234e7a6539f28d9506a1`.
- `data/alshanex_familiars/loot_table/chests/inserts/additional_blacksmith_loot.json` SHA-256 `691376ecd36053070ff9f69940c87d3facd5f6dd5a85f4b0719ac2d16854bdf8`.

## Localizadores e validação

- `net/alshanex/alshanex_familiars/item/consumables/BrokenShield.<init>()V` — class SHA-256 `3c89ed55023009c2672fc530438ba3fce8652ab371f96b1ad7eef61e230b8c4f`; code SHA-256 `127fda1cdb1b3a03e0f50a9a22281026a9dd3798da9a1bfbb3422724b5129916`; offsets 5, 8, 9, 12, 15, 20, 27, 30, 31, 34, 37.

[Replay 47682325633 / job 146186012648](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47682325633/job/146186012648) success. Lacunas acima impedem promoção do contrato. NO_MUTATION; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; provider_universe_closed=false.

## Consumidor de dano — replay 47708945519

`net/alshanex/alshanex_familiars/event/ServerEvents.onDamageTaken(Lnet/neoforged/neoforge/event/entity/living/LivingDamageEvent$Pre;)V`, class SHA-256 `e4f58cad4b57043ecf89b5692d98dd61315464528a633ecbb06a26647304d9fa`, code SHA-256 `599eedc520f2c123c344b04e7709efb288f90e3e417c27ba2f009467c3e066a4`: @120–132 exige vítima AbstractSpellCastingPet; @262–268 lê getIsBlocking; @275–287 instancia Random e compara nextInt(100) com 10, saltando se >10. Logo 11/100 resultados equiprováveis (0–10 inclusive), não 10%. @291–292 solicita setNewDamage(0); @296–379 animação block, partículas Evocation e SHIELD_BLOCK. Não há decremento de BLOCKING nesse ramo, nem filtro local de tipo de dano. A decisão final permanece no pipeline de dano do NeoForge. [Replay SHA-exato success](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47708945519/job/146269860523). Falta fechar aquisição por shrinking e a ligação efetiva do insert; não promover automaticamente. NO_MUTATION.
