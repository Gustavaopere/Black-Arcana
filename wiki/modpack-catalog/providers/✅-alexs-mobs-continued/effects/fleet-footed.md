# Fleet Footed

**⚠️ Contrato técnico estático parcial — publisher 2.3.0.** MobEffect independente, não novo cast.

## Identidade

`alexsmobs:fleet_footed`; AMEffectRegistry.<clinit> @296–307; factory $16; `com.github.alexthe666.alexsmobs.effect.EffectFleetFooted`, classfile SHA-256 `f2593c54ade88d4a8b1a5dc4dcd009747388bb29c393dc0e32f72c62399ebabe`.

## Comportamento, parâmetros, targeting e produtores

BENEFICIAL. SPRINT_JUMP_SPEED_MODIFIER em alexsmobs:fleet_footed_speed, +0.20000000298023224 ADD_VALUE MOVEMENT_SPEED. sprint&&!onGround&&lastDuration>2 adiciona modifier permanente se ausente; removeEffectAfter=5, decrementa por callback; remove quando <=0 ou lastDuration<2. removeAttributeModifiers chama amRemoveBonus com guards null/presença. Jerboa.mobInteract, ramo após super não SUCCESS, !isFood e tag JERBOA_BEGS_FOR, nextFloat<=0.3 solicita 12000 ticks amp0; ramo anterior de cura/befriended é distinto. hurt aceito remove efeito de atacante LivingEntity.

## Lacuna material

Fechar hasModifier/rl, tag e consumo, demais gates. Contador em instância do efeito; não assumir estado por portador. Custos/consumo de produtor não equiparados a custo do status.

## Proveniência e validação

Publisher 2.3.0, Minecraft 1.21.1 / NeoForge / Java 21, alexsmobs-2.3.0-neoforge-1.21.1.jar, 27476475 bytes, SHA-1 `334e83466ebbe1f9261cbe0a313066142c283472`, SHA-256 `6f97115d2de3fcd770fb8fb1305098daed36e03ea342d3251fc4f299424a5898`. Modlist 2.1.13 diverge do fingerprint físico histórico 2.3.0; não transferir contrato entre versões. [CI 47588917226/job 145890435767](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/job/145890435767) SUCCESS, [artifact 15962321343](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47588917226/artifacts/15962321343), independent.json SHA-256 `e8e176a3a2c93c816615a1257cba25022b1c1ee377201fbb33a4f8f6371f4d27`, ZIP SHA-256 `697cdb1a99c9516107608014d2d653e799659363730f731e3aa39d9f44d5b230`, conferidos. [Reprodução](../ARTIFACT-VERSION-DIVERGENCE-2.3.0.md).

## Autoridade e integração

Provider/host mantêm lifecycle, estado, consumo e execução; parâmetros são observáveis para futura interoperabilidade, não hooks homologados. Não duplicar efeito/dano, não inferir aceitação, configuração efetiva ou custos externos. NO_MUTATION / fail-closed.

static_technical_contract=PARTIAL; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; perk_certification=NOT_CERTIFIED; provider_universe_closed=false.
