# Bard Shard (item legado)

**Alshanex Familiars 5.1 · contrato técnico estático certificado.**

## Identidade e evidência

ID `alshanex_familiars:bard_shard`; ItemRegistry.<clinit>()V @778, registro e factory na sequência. Registry SHA-256 `4d61d8304015270a67dcc555a2a41c291bf2fc15ba7a6652da9aa684672127e9`, corpo `91f1269174b4fdd9e47f0c159660ea52b687520625b4a3ac09c2ec3721b9c0c4`. Classe `net/alshanex/alshanex_familiars/item/shards/BardShard`, SHA-256 `f777b97cd1b1286f65fc1050f4cb86d8986d45f80b22aa98343199408f1cbce4`. Publisher CF 9681347, JAR `alshanex_familiars-1.21.1_v5.1.jar`, SHA-256 `5044b0c905e73d3c986e395fa0e8c68eff509b4aba6e735c9639bb42d55d86d2`. Minecraft 1.21.1 / NeoForge / Java 21. Identidade física instalada não verificada. Registro condicionado: ItemRegistry.<clinit> @769–799 consulta isTunesNTomesInstalled(), se falso BARD_RUNE=null; se verdadeiro registra o item. A presença efetiva da dependência não é presumida.

## Ativação, custo e autoridade

Item legado distinto do ritual de altar homônimo, quando existente. Herda `net/alshanex/familiarslib/item/AbstractRuneItem` (FamiliarsLib 2.1, CF 9681334), raridade EPIC e pilha máxima 16. `useOn(UseOnContext)InteractionResult` lê Level, Player, posição clicada e stack da mão; @22–25 solicita `shrink(1)` **antes** de chamar `spawnFamiliar(Level,Player,BlockPos)` @28–33. Se Player for ServerPlayer, @36–52 dispara o critério SHARD_TRIGGER; retorna SUCCESS @55–58. Não há gate explícito de lado, criativo, player nulo, espaço livre, mana ou cooldown nesse método, nem rollback em caso de spawn recusado. O custo é uma solicitação de redução do stack, não prova de alteração efetiva em toda execução.

## Efeito, parâmetros, estado e targeting

`spawnFamiliar(Lnet/minecraft/world/level/Level;Lnet/minecraft/world/entity/player/Player;Lnet/minecraft/core/BlockPos;)V`, corpo SHA-256 `d2962a2dd55e65ca419674a55b8f7a1b8abf3cf0692914f50ddd6848e86262b1`. @4 resolve `Field net/alshanex/alshanex_familiars/registry/EntityRegistry.BARD_PET:Lnet/neoforged/neoforge/registries/DeferredHolder;`; @14 constrói `Method net/alshanex/alshanex_familiars/entity/BardPetEntity."<init>":(Lnet/minecraft/world/entity/EntityType;Lnet/minecraft/world/level/Level;)V`. @21–25 solicita setIsImpostor(false). Posiciona a entidade no centro do bloco clicado + (0,1,0), copia yaw do jogador e solicita uma única inclusão no Level; o boolean de addFreshEntity é descartado. Não define dono/summoner, não chama tame ou finalizeSpawn nem grava NBT explicitamente no corpo do item. Não confundir invocação com vínculo, spawn aceito ou cast; lifecycle subsequente pertence à entidade/biblioteca (ver [Familiar Survival](../systems/familiologist-familiar-survival.md)). Dano, AOE, duração, level e alvo de combate não se aplicam à ação de item; as habilidades são outros contratos.

## Grafo técnico, validação e integração

- `AbstractRuneItem.<init>()V` corpo SHA-256 `f82774f63f2ad18a808bd2149ed3943972f56153eba87a0194ffdb78022cda79`.
- `AbstractRuneItem.useOn(Lnet/minecraft/world/item/context/UseOnContext;)Lnet/minecraft/world/InteractionResult;` corpo SHA-256 `03eda6248758c20d41fbe2b347ec6095137219dfcdfd3b0d3dded9b1f6a297df`.
- `AbstractRuneItem.triggerShardAdvancement(Lnet/minecraft/server/level/ServerPlayer;)V` corpo SHA-256 `e8b9607db76017a8facffb1d60489f53ff01f8432a3145218383e832b1f77b16`; classe SHA-256 `a247755448ed2a54950c782c8c61a6f5dec4d629b50f762c22f20fb5fb354014`.
- [Replay SHA-exato aprovado](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47916229905/job/146966757200), linhas ALSHANEX_51_NEXT, classe, método, offsets e hashes acima. [Guia do desenvolvedor](https://wiki.pixeldreamstudios.net/mods/alshanex-familiars/items) corrobora o uso legado; não substitui prova do JAR. Boundary observável: custo, seleção de tipo e chamada addFreshEntity; não duplicar spawn ou premiar Mastery pelo retorno SUCCESS. `NO_MUTATION`, `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`.

## Atributos-base do tipo invocado

[Builder registrado, valores explícitos e hash 5.1](../PUBLISHER-5.1-INVENTORY.md#reconciliação-de-registros-e-atributos--replay-47967685831), replay publisher 47967685831. Não confundir atributos-base com valores persistidos ou modificados pelo roster.
