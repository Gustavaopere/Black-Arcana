# Mana Force Blade

**Lâmina com afinidade e guarda** · `apprenticecodex:mana_force_blade`

Apprentice's Codex 1.0.1.1 (`apprenticecodex`) · Minecraft 1.21.1 · NeoForge 21.1.250 · Java 21 · `apprentice_codex-1.0.1.1-mc1.21.1.jar` · SHA-1 `a3f9c73ebd77d15b7e77ae14f4d0f695fec3b7cf`

**Leitura técnica em português.** A escola do primeiro espaço altera dano e custo. A guarda pode desviar impactos e originar uma resposta mágica. `apprenticecodex:mana_force_blade_sheath` é o modelo auxiliar da bainha em `ManaForceBladeSheathLayer`, sem ação de combate própria.

## Ativação e consumidores

`ItemRegistry.MANA_FORCE_BLADE` → `initializeSpellContainer` cria `ISpellContainer.create(1, true, false)` quando ausente em instanciação, criação e inventário servidor. `MagicTools.getImbuedSpellSchool` lê o slot 0. O upgrade de espaço devolve pilha vazia. `ManaForceBladeEvents.onLivingHurt` escuta `LivingIncomingDamageEvent` não cancelado de atacante vivo direto com o item na mão principal, excetuando o contra-ataque em andamento. `setAmount` @91 atualiza o valor proposto.

Com Epic Fight carregado, `use` consome na mão principal e o ramo de guarda vanilla sai. `ManaForceBladeEpicFightEvents` instala por UUID no servidor o listener `TAKE_DAMAGE_INCOME` em −1. Exige `GuardSkill` mantida, lâmina na mão principal, origem à frente (produto escalar com olhar horizontal normalizado positivo) e ausência de `GUARD_PUNCTURE`. `event.isParried()` determina guarda perfeita. O pagamento e a resposta podem ocorrer mesmo em evento já cancelado. Se ainda necessário, chama `guard` com impacto Epic Fight ou 0,5 e recuo 0,25 mais `min(0,1 × impacto, 1)` para a fonte Epic Fight. Se ainda não cancelado, cancela e marca `BLOCKED`. Sem Epic Fight, uso de até 72.000 ticks e `onLivingAttack` com dano positivo, servidor e item em uso. `tryHandleGuard` @101 bem-sucedido cancela o evento. Guarda perfeita se tempo usado ≤10 ticks por padrão.

## Parâmetros e custos

- Durabilidade 2.031, mão principal +5 dano, −2 velocidade. `B` parte de 6 e aplica efeitos de dano dos encantamentos sem requisitos, com semente 0. Com escola e escala `k` positiva, `M = SPELL_POWER × poder_da_escola × k` (atributo da escola ausente vale 1). Senão `M = 1`. `k` padrão 1 em 0…10. O evento pede `max(0, valor recebido + B × (M − 1))`.
- `hurtEnemy` @33 solicita mana no servidor uma vez por jogador/tick com escola, `k` e custo positivos. `B × 3 × max(0, 1 + (M − 1) × 1)` por padrão, fatores configuráveis em 0…10.000 e 0…10. `spendMana` corta saldo em zero e dispensa `instabuild`. A alteração do evento não faz teste prévio de saldo. `ChangeManaEvent` limita aumentos ao saldo anterior durante guarda por padrão.
- `ManaForceBladeGuardLogic` distingue projétil direto ou origem distante ≥3 blocos do resto. Por ramo e pilha, guarda comum exige a cada 20 ticks saldo para 20 de mana à distância ou 50 de perto e pede desgaste de 1 ou 2. Guarda perfeita ignora o custo. Intervalo de resposta 5 ticks por ramo. No uso vanilla, soltar pede cooldown de 40 ticks salvo graça de uma liberação em até 40 ticks após guarda perfeita, ambos configuráveis.
- Distância descarta o projétil entrante mesmo entre respostas. Origina `apprenticecodex:mana_force_blade_projectile` no projétil, meio do emissor ou olhos, na direção do defensor a 2,45 blocos/tick. Dimensões 0,25 × 0,25, sem gravidade, descarte com `tickCount > 60` ou colisão aceita com bloco ou alvo válido. `EventHooks.onProjectileImpact` pode vetar. `CombatTools.isValidCombatTarget` resolve partes de vivos e End Crystal, filtra espectadores, aliados protegidos, dono, montaria compartilhada e PvP vedado. Pede `B × M` ou 1,5 vez isso na perfeita.
- Perto, fonte presente recebe impulso na direção de afastamento normalizada (olhar se distância² < 10⁻⁷), X/Z ×1,6 e Y 0,35. Só a perfeita contra vivo pede também `B × M`. Ambas as respostas usam `apprenticecodex:mana_force_blade`, `NO_KNOCKBACK` para o dano, escola nula em `CombatTools.applyDamage` e fator `2 − Utils.softCapFormula(SPELL_RESIST)` em vivos antes de defesas posteriores. N/A para área própria.

## Autoria e ciclo de vida

O defensor é dono do projétil. `damage` e `color` são salvos e a cor é sincronizada. `CUSTOM_DATA` acompanha os relógios dos dois ramos e a graça, que é consumida ou invalidada após o prazo ou retrocesso. Os dados persistentes do jogador guardam `mana_force_blade_attack_mana_spent_tick` e `SyncManaPacket` informa o saldo. Logout ou clone limpa a marca de instalação Epic Fight.

## Contrato de integração

`LivingIncomingDamageEvent` e `TAKE_DAMAGE_INCOME` têm responsabilidades diferentes. `resolveDamageMultiplier` e `tryPayPeriodicGuardCost` são pontos para investigar custo e afinidade. Para Mastery deduplicar o bloqueio por impacto e separar o resultado da resposta, sem inferir dano líquido a partir do custo. O RPG Skill Tree controla perks e Mastery. O Black Arcana preserva as regras de mundo e não repete a ação nativa. Enshrouded apresenta o estado confirmado.

## Evidência e teste

Classes no [manifesto](../EXACT-1.0.1.1-N2-EVIDENCE.json), com prefixos SHA-256 do bytecode. [Roteiro de reprodução](../EXACT-1.0.1.1-N2-SCOPE.md).

[ManaForceBlade](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/manaforceblade/ManaForceBlade.java) · `8ef89911b90383e6` · [ManaForceBladeEvents](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/manaforceblade/ManaForceBladeEvents.java) · `8d2936dce3e7b2cd` · [ManaForceBladeGuardLogic](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/manaforceblade/ManaForceBladeGuardLogic.java) · `ad6c464f042b3dc9` · [ManaForceBladeProjectileEntity](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/manaforceblade/ManaForceBladeProjectileEntity.java) · `de5323d56a860036` · [ManaForceBladeEpicFightEvents](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/manaforceblade/ManaForceBladeEpicFightEvents.java) · `718dcab9cbd5d62c` · [EpicFightManaForceBladeCompat](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/compat/epicfight/EpicFightManaForceBladeCompat.java) · `343a9d6c5fc50e6e` · [ManaForceBladeServerConfig](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/config/item/ManaForceBladeServerConfig.java) · `d1fc683e4bbcbc1c` · [ManaForceBladeSheathItem](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/item/manaforceblade/ManaForceBladeSheathItem.java) · `daab3bd6dfa0702b` · [ManaForceBladeSheathLayer](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/renderer/ManaForceBladeSheathLayer.java) · `caf46232e48d287b` · [CombatTools](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/utility/CombatTools.java) · `f292b25c085ba664` · [MagicTools](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/utility/MagicTools.java) · `223d382eaaa44b73` · [EntityRegistry](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/registry/EntityRegistry.java) · `ce6f522d9ddc9f0c` · [ItemRegistry](https://github.com/hexqua/apprentice_codex/blob/ba81b0486aa39e125d2f23ed628c4d3348c6d492/src/main/java/jp/aquafactory/apprenticecodex/registry/ItemRegistry.java) · `c1ffe791d657174b`

- `data/apprenticecodex/damage_type/mana_force_blade.json` · SHA-256 `a3727d58f4d60686b07b913d9b46692734ba9351b9ed35c29e1ff6aeb9a900da`

`javap -p -s -c -classpath "$JAR" jp.aquafactory.apprenticecodex.item.manaforceblade.ManaForceBlade`

**NÃO VERIFICADO em jogo.** Comparar ataque sem saldo, múltiplos alvos no mesmo tick, guarda perfeita no limite, colisão vetada, troca de pilha e eventos Epic Fight previamente cancelados.

`STATIC_TECHNICAL_CATALOG_ONLY` · `mutating_hook=NOT_VERIFIED` · `physical_qa=NOT_TESTED` · `NO_MUTATION`
