# Fire Fist no publisher Alshanex 5.1

Escopo de documentação técnica estática do cast, seus impactos e a origem Scorcher. A auditoria compara as versões declaradas da [modlist do RPG Skill Tree](https://github.com/Gustavaopere/neoforge-rpg-skilltree/blob/79e0af048234188e026ccd88a82bcbbc71cf0a5e/PROJECT-INSTRUCTIONS/modlist/modlist.md) com arquivos de publicação identificados por hash. A identidade por bytes do perfil instalado continua `NOT_VERIFIED`. [Ficha Fire Fist](spells/fire-fist.md) · [Inventário 5.1](PUBLISHER-5.1-INVENTORY.md) · [Selo reproduzível](EXACT-5.1-FIRE-FIST.json)

| Artefato | Versão | CurseForge projeto/arquivo | Bytes | SHA-1 |
|---|---|---|---:|---|
| Alshanex | 5.1 | 1171602/9681347 | 27.068.800 | `063a3422929d55ff2d96f5a3b4822ef3d933ac8e` |
| Iron’s Spells | 3.16.4 | 855414/9702219 | 13.900.016 | `6a3758ab1861176cebe5fb0b3b536a0b3f678213` |
| FamiliarsLib | 2.1 | 1316458/9681334 | 817.995 | `01bc16e87f101c609e00c62d232470eb6eea1443` |

O manifesto guarda o SHA-256 dos arquivos, classes e métodos selecionados. `HikenSpell` e `HikenEntity` têm os mesmos hashes SHA-256 de classfile observados na 4.0.3. `AbstractSpell`, `AbstractMagicProjectile` e `SpellDamageSource` também são byte a byte iguais nas versões Iron’s 3.16.3 e 3.16.4 inspecionadas. Scorcher e o FamiliarsLib foram inspecionados nas novas versões.

## Binding e parâmetros

`PetSpellRegistry.<clinit> @63–73` instancia, registra e atribui `HIKEN`. `HikenSpell.<init> @9–80` usa o ID `fire_fist` e declara Fire, RARE, max 5, cooldown 20 s, tempo base 10, mana base 60 e incremento 15. Seu poder bruto tem base 1 e incremento 1. `AbstractSpell.getSpellPower` combina esse valor com multiplicador configurado, `SPELL_POWER` e `SchoolType.getPowerFor`. Com ator vivo, o termo bruto é (1 + (L−1) = L). `getDamage @0–12` aplica (5+5S). `getRadius @0–9` aplica (2+trunc(S)). O display usa (D/3) com formatação de duas casas, igual ao argumento de dano antes da formatação.

A configuração da magia e o modo LONG passam por `attemptInitiateCast` e `castSpell` no Iron’s, incluindo aprendizado, recast, origem, checagem de mana, cooldown e eventos de pre-cast/cast. A fórmula de mana e o cooldown da ficha são getters antes da decisão de admissão. Para o caminho LONG de ator vivo, o cast efetivo usa `round(10 × float(2 − softCapFormula(CAST_TIME_REDUCTION)))`. O callback nativo de Fire Fist cria os projéteis antes de chamar o callback base. `allowCrafting` e `allowLooting` retornam falso.

`EntityRegistry.<clinit> @411–421` registra `alshanex_familiars:hiken`; a fábrica `lambda$static$24 @11–17` declara 2 × 2 e tracking 4. Os overloads do projétil ligam o registry, ativam `noGravity` e gravam o owner. A classe própria retorna velocidade 1,15. A preparação chama três vezes `new HikenEntity(Level,LivingEntity) @54–60`, calcula a origem lateral, escreve `D/3` e `R`, e usa `shoot(getLookAngle())`. Perfuração infinita grava −1 no dado sincronizado do Iron’s. As chamadas de inserção pedem a criação de até três entidades e descartam os retornos.

## Trajetória e impacto

O tick próprio chama `AbstractMagicProjectile.tick @1` e em seguida `createParticleSphere @5`. A base usa movimento escalado pelo getter de velocidade, clip de bloco sem fluidos, raycast de entidades, exclusão de owner e teste de aliados. `ProjectileImpactEvent` governa o callback de impacto em entidade antes de `onHit`. A chamada de bloco do detector é uma etapa separada. A base pede descarte quando a idade passa de 300. A classe própria não inclui um timer de percurso menor ou um limite de distância dependente de (R).

`HikenEntity.onHit @4–7` guarda execução no servidor. No caminho de bloco, `SPELL_GREIFING @36–48` controla a criação de `Explosion`. A source é HIKEN com o projétil direto e o owner, potência `R/2 @93–97`, fogo ativo e `DESTROY @99`. A chamada de `ExplosionEvent.Start.isCanceled @138` controla `explode @145` e `finalizeExplosion(false) @150`. Seus efeitos adicionais dependem dos consumidores do Minecraft e NeoForge. Depois desse bloco de controle, a área manual roda quando há owner, com inflação fixa 3 em `@170–173`. No fim do ramo de bloco, a classe usa `R` no efeito visual e solicita descarte em `@403`.

No caminho de entidade, a consulta usa inflação fixa 2 `@429–432`. Os caminhos manuais consultam `LivingEntity` na caixa atual do projétil, excluem owner, aliados segundo o owner e candidatos mortos. A checagem do owner em bloco pula o grupo manual quando ausente. O ramo de entidade chama `owner.isAlliedTo @481` sem uma checagem local equivalente, motivo para incluir owner não resolvido na QA. A rota própria não adiciona teste esférico, linha de visão ou falloff aos grupos manuais.

Nos dois ramos, a source vem de `HIKEN.getDamageSource(projétil,owner)`. `AbstractSpell.getDamageSource` delega a `SpellDamageSource.source`, e a escola Fire padrão aponta para `ISSDamageTypes.FIRE_MAGIC`. O método próprio chama `LivingEntity.hurt @261/520` diretamente. Seguem impulso e `setRemainingFireTicks(200) @306/565` após o descarte do booleano retornado pelo dano. Esses são pedidos de estado ao host. O caminho de entidade termina sem `consumeEntityImpact`, sem chamada a `super.onHit` e sem descarte próprio. O servidor deve confirmar impacto repetido, imunidades, aceitação do dano, fire ticks e interação com proteção. As três caixas de projétil sobrepostas podem selecionar a mesma vítima.

## Rota do Scorcher

`ScorcherPetEntity.registerGoals @5–6` chama `initializeAttackGoal(2)`. `createAttackGoal(FF)` reúne listas de ataque, defesa, movimento e suporte por tags. Em `@56–77`, fornece HIKEN a `WizardAttackGoal.setSingleUseSpell` com 400, 500 e os dois parâmetros de qualidade convertidos com `f2i`. O host sorteia inclusivamente o atraso e o nível. A flag de uso único é gravada antes da tentativa de cast pelo goal. A espera pode progredir durante o processamento do goal com alvo e fica separada do cooldown configurável da magia.

`FamiliarsLib 2.1 AbstractSpellCastingPet.getOriginalQualityValues` define 0,1–0,3 e `getTrinketQualityValues` define 0,4–0,6. `initializeAttackGoal` e `updateGoalSafely` passam esses valores ao criador do goal. Convertidos em inteiros, ambos os pares dão 0–0 no caminho de uso único. `AbstractSpellCastingMob.initiateCastSpell` cria `SpellData` com esse nível antes de verificar as condições do cast. A chamada observada pede nível 0. A aceitação e a sequência dinâmica da IA exigem validação em jogo. O compêndio do Scorcher inclui HIKEN como referência de spell.

## Reprodução

Com Java 21 e os JARs publicados da tabela:

```sh
python3 docs/qa/alshanex_51_fire_fist.py \
  --alshanex /caminho/alshanex_familiars-1.21.1_v5.1.jar \
  --irons /caminho/irons_spellbooks-1.21.1-3.16.4.jar \
  --familiarslib /caminho/familiarslib-1.21.1-2.1.jar --verify
```

Os hashes e descritores são conferidos junto de pontos de execução selecionados, registro e recursos tipados. Nenhuma classe do mod é executada na inspeção. A prova não promove outras fichas a partir da igualdade de uma classe. `mutating_hook=NOT_VERIFIED`, `physical_qa=NOT_TESTED`, `perk_certification=NOT_CERTIFIED`, `mutation=NO_MUTATION`. Para QA física, cobrir bloqueio de explosão, área após colisão de entidade, alvo aliado e alvo sem owner resolvido, descarte, três spawns, alcance visual, dano efetivo e a rota do Scorcher.
