# Soul Vulture

## Identidade e evidência

ID `alexsmobs:soul_vulture`; AMEntityRegistry.<clinit> @593–604, bootstrap 228; Code a7bee0e33ceb17057ad4a411137d1df89fa6b915719a0dfc0950a5e6d6e695e7. EntitySoulVulture SHA-256 ccf0a6be84a49b3a9abb29f0107df1b1477ce414d82016c3d51e9dae9fa7ec56.

Publisher 2.1.13, Minecraft 1.21.1/NeoForge, alexsmobs-2.1.13-neoforge+1.21.1.jar, 27452738 bytes; SHA-1 50ddafdf3d12b33331e4eecb4ab514ae451baadd; SHA-256 eef0b4d36f1e40292b23f90ad3052e2e9aace3a33c6a48c65b8b5f2b061ab6c8. Modlist documentada; não alegar fingerprint local. Evidência 48654038711 SUCCESS no HEAD b7859ed211aab6dae4c7210ecf72f6f7fc224faa, [artifact 16461571566](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48654038711/artifacts/16461571566), ZIP SHA-256 617c1cef78f229a65d7305b82162cd6d0dc718a7504b5efb3aea0318e2d8f4cb, JSON SHA-256 880ec3593c0cb3e60e57b40e1f31e5b2e254ed7b7434dc157c283aa7214f1ada; grupo recent_fauna_consumers, registry_census e resources. Complemento 48629656350 SUCCESS, HEAD ddda2a5f978fd5f0d05dc4f5b401a932e4a339da, [artifact 16447162269](https://github.com/Gustavaopere/Black-Arcana/actions/runs/48629656350/artifacts/16447162269), ZIP SHA-256 c3779ccc3e019a0973872eb84feff68b40fffadddcd4a0daafedbb83feed02f5, JSON SHA-256 e20839b0e203b6752009e00b0573456eee2a2852668f6438ddf6cd32848d6b5f; grupo remaining_fauna_triage. Digests recalculados. Reprodução docs/qa/alexsmobs_230_differential.py --interoperability-followup-output nos respectivos HEADs.

## Contrato técnico observado

**Comportamento:** AITackleMelee classe SHA-256 25d592d6a932e196b428f79921878d886460229ac806b8c9bed4acc4014428e9. canUse Code c296605852d40b3d9a94aa5f64e308dba2c8c95308fd708f1c80309b032ae50a exige alvo não nulo e shouldSwoop, seta flying. tick Code a19dca699baf572dc53cd368ef4d958067927e6aba5696fe976eb6f5babb7e66: tackling=flying; aproxima x/z do alvo e y+eyeHeight à velocidade 2; orienta yaw por atan2(selfZ-targetZ,selfX-targetX)*57.2957763671875−90. AABB do atacante inflada em 0.30000001192 deve intersectar a do alvo e tackleCooldown=0. Rearma 100+nextInt(200) ticks antes de solicitar AMCompat.hurt com mobAttack(self), a=ATTACK_DAMAGE efetivo convertido em float. Só se hurt=true, health<maxHealth−a e soulLevel<5 incrementa soulLevel, pede heal(a), evento 68. stop Code 0ac84d931d2e64bb897eed44a79ef99faaf818ae51c11db3d5a615f34e1bcbad limpa tackling. Não confundir dano solicitado com dano efetivamente drenado.
**Targeting/lifecycle:** registerGoals Code c5ddcc78346e74639b0975f2864dea5b70f4e45d118e7dd0782de9c465bee437: ataque prioridade 3, retaliação exclui EntitySoulVulture; EntityAINearestTarget3D Player e AbstractPiglin prioridade 2, AbstractVillager prioridade 3. tick decrementa tackleCooldown positivo e troca navegação/gravidade conforme flying.
**Lacunas:** shouldSwoop, atributos base, persistência, critérios de hasSoulHeart, seleção da loot table e demais consumidores de soulLevel. Sem custo independente de mana.

## Interoperabilidade

Provider mantém autoridade sobre execução, estado, custos, targeting e settlement. Pontos conceituais são parâmetros observáveis; não constituem hooks homologados. NO_MUTATION / fail-closed. Sem duplicar efeitos, consumo, dano ou spawn.

static_technical_contract=PARTIAL; mutating_hook=NOT_VERIFIED; physical_qa=NOT_TESTED; perk_certification=NOT_CERTIFIED; provider_universe_closed=false.
