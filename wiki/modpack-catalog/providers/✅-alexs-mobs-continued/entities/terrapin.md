# Terrapin

**Estado:** ⚠️ PARTIAL — raiz mecânica observada, contrato N2 ainda não certificado.

## Identidade e versão

Publisher Alex's Mobs Continued 2.1.13, Minecraft 1.21.1, NeoForge, mod ID alexsmobs, SHA-1 `50ddafdf3d12b33331e4eecb4ab514ae451baadd`, SHA-256 `eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8`, 27452738 bytes. AMEntityRegistry.<clinit> Code `a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7`. Registro `alexsmobs:terrapin`, @1477–1488, bootstrap #280. Classe EntityTerrapin SHA-256 `5c1989445b82b4b98fb304533decf9a18e8609ffde08485c294f5f843664fa13`.

## Comportamento, parâmetros, targeting, custos e estado

**Mecânica:** casco giratório com dano atribuído ao lançador. tick()V Code 7ceb67b8f2b9c1513b5df1b84772c1183ff1d8f90fec45c9cd6bde35237a2a2d @181–325: se ramo de spin, chama handleSpin(); vivo, spinCounter>5 e !baby → getEntitiesOfClass(LivingEntity,AABB.inflate(.30000001192092896)), exclui isAlliedTo e qualquer EntityTerrapin; para cada solicita hurt(mobAttack(lastLauncher se não nulo, senão this),4+nextFloat()*4), ignora retorno. Dano solicitado no intervalo float [4,8] sujeito arredondamento, sem dedup de entidade ou side guard explícito nesse trecho. @325–457: morto desliga spin; horizontalCollision e changeSpinAngleCooldown==0 → cooldown10, collideDirectionAndSound, yaw=(spinYRot−180 se eixo X, senão180−spinYRot)+nextInt(40)−20; copySpinDelta(yaw,ZERO). Se já cooldown, maxRollTime−=30. Cooldown positivo decrementa no mesmo callback. Save/read 2eabe2932f89ea08e09e7d8c9bab5b06771624c312fdc21e98aa6d56f3d40703 / efac6395edac093ab5b32ebd7cd6aa1a6bddf2c64918a97c1675b08979063e33: TurtleType, ShellType, SkinType, TurtleColor, ShellColor, SkinColor, HasEgg, Bucketed; nenhum spin/launcher nessas rotinas adicionais. Falta spinFor, handleSpin, producer de lastLauncher, parâmetros de duração/velocidade, gate de lançamento e persistência/bucket; não declarar custo ou hit efetivo. Boundary: lançamento, collision, targeting/dano, owner attribution.

## Validação e integração

[CI 47965172053](https://github.com/Gustavaopere/Black-Arcana/actions/runs/47965172053) SUCCESS no HEAD `ffed02f00b3e8591e4f05ff3dce6bc245c1ff690`, artifact 16124658983, ZIP SHA-256 `390694f6dc26ec72d6549fba5c66064cac8f74f87c55f197808a5a505f212d05`, interoperability-followup.json SHA-256 `2d0b8112e972260e410324b4ff14d7efa9aaec7386c3edec3d6ed430820728c4`, ambos recalculados. Grupos candidate_gameplay_roots e registry_census; reproduzir `docs/qa/alexsmobs_230_differential.py --interoperability-followup-output` no HEAD citado. Modlist sibling main d1de8f878c48240b12764cde34a7679d51fa5cbc registra #21 2.1.13; sem inspeção física atual. Autoridade permanece do provider, `NO_MUTATION`, hook `NOT_VERIFIED`, QA `NOT_TESTED`. Não adicionar ao ledger N2 antes do fechamento material; objeto amplo, não nova magia estrita.
