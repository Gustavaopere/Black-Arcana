# Cleric Cleanse Transformation

**⚠️ Contrato parcial — produtor e transformação comprovados; contexto do cast host pendente.**

## Identidade e ativação

Publisher 5.1, CF 9681347, SHA-256 `5044b0c905e73d3c986e395fa0e8c68eff509b4aba6e735c9639bb42d55d86d2`; Minecraft 1.21.1, NeoForge, Java 21. Identidade da cópia instalada não demonstrada. [Replay publisher 47972031659 / job 147160212135](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47972031659/job/147160212135), ALSHANEX_51_NEXT / EVENT_METADATA / CONFIG.

`net/alshanex/alshanex_familiars/mixin/CleanseSpellMixin`, classe SHA-256 `48ab6855c2d2acb15f8604586c82ff019104bc3cc82d597da1429076ef7a652a`. @Mixin CleanseSpell de Iron's Spells 3.16.4, @Inject onCast TAIL, remap=false. Método `alshanex_familiars$cleanseNecromancerPet(Level,int,LivingEntity,CastSource,MagicData,CallbackInfo)V`, corpo SHA-256 `b0b6ea6f5c51302810c0b2ec3a06e7e445cbb8813e5784391db16778b9849a87`.

## Cadeia causal, parâmetros e alvo

Consulta LivingEntity na AABB de dimensões 6×6×6 centrada no centro da bounding box do caster @0–22 (não raio esférico 6). @25 binding para lambda, forEach @30. Lambda `lambda$alshanex_familiars$cleanseNecromancerPet$0(Lnet/minecraft/world/entity/LivingEntity;)V`, corpo SHA-256 `319a2b6f889bf5f7a566ade0ff67b0c4740ee4f0ea62c37a91b13867d19af2ff`: exige NecromancerPetEntity @1 e getSummoner()==null @13–16. Constrói ClericPetEntity pelo registry CLERIC_PET no nível do alvo @23–36; copia XYZ e yaw @40–61; solicita addFreshEntity @69 e descarta resultado @72. Solicita partícula Blastwave cor HOLY, escala 2, uma partícula em Y+0.16500000655651093 @73–121; remove original DISCARDED @128 mesmo sem confirmar inclusão. Não transfere dono, estado, atributos ou NBT explicitamente. Não equiparar getSummoner nulo a prova de ausência de UUID persistido. Sem custo adicional, cooldown, filtro de spell level ou guarda de lado explícitos no mixin; custo e autoridade do cast original pertencem ao host.

## Limites e integração

Distinto de [Cleric Zombie Conversion](cleric-zombie-conversion.md) (ZombieVillager vanilla) e do [Cleric Shard](../items/cleric-shard.md). Pendente verificar corpo onCast e cadeia de execução do host pinado, incluindo lado e custo, antes do certificado. Não duplicar spawn nem creditar kill/Mastery por descarte. NO_MUTATION; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; provider_universe_closed=false.
