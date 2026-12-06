# Samurai — gema

**✅ Contrato técnico estático — fonte da release 8.9.0, sem paridade binária comportamental comprovada** · Apotheosis 8.9.0

## Contrato vigente — 8.9.0

JAR anteriormente identificado: `Apotheosis-1.21.1-8.9.0.jar`, SHA-1 `2d8b59070a221bcc2e3ea08b3b48cbf034b77c71`, SHA-256 `23a8b4a21d0d8744f097c77c8a96fcba14c4b95f3b1bb542412f40dab272872e`; Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21. [JSON da release](https://github.com/Shadows-of-Fire/Apotheosis/blob/7dd7cec26830074f1745529eb8f1f533092733d0/src/generated/resources/data/apotheosis/gems/core/samurai.json), blob `9e9ef9a8f291472cc56e5ac89f2a06ff9dd09e30`, igual ao histórico. AA 2.11.0, Placebo 9.9.4. A modlist publicada ainda indica 8.8.0; identidade física prévia, sem nova inspeção. [Evidências e delta por classe](../../GEMS-CORE-8.9.0.md).

Crítico, toughness, velocidade, esquiva: rotas de crítico, projétil e dodge AA sem alterações pertinentes. Movement_speed pode ser limitado pelo toggle de botas no Player. Ajuste de tooltip de alcance não modifica cálculo de esquiva.

Os parâmetros e as cadeias históricas abaixo foram confrontados com as alterações das releases fixadas e permanecem aplicáveis no recorte delimitado, com as ressalvas acima e no dossiê. As URLs e hashes da seção histórica não identificam o JAR atual. `PINNED_SOURCE_WITH_RELEASE_SHA_ONLY` / `NO_MUTATION` / `NOT_VERIFIED` / `NOT_TESTED`.


## Identidade e proveniência

Registry dinâmico gems; ID `apotheosis:core/samurai`; item e codec `apotheosis:gem`. [JSON stock](https://github.com/Shadows-of-Fire/Apotheosis/blob/e825cd9dcb9a6fff5e163659812ff32390e343a6/src/generated/resources/data/apotheosis/gems/core/samurai.json), Git blob SHA-1 `9e9ef9a8f291472cc56e5ac89f2a06ff9dd09e30`. Apotheosis-1.21.1-8.8.0.jar, SHA-1 histórico 1e4837fcaf24fe73dba1082656736d872690b303 (modlist #30 22/09/2026); Minecraft 1.21.1 / NeoForge 21.1.250 / Java 21; Apothic Attributes 2.10.1 SHA-1 histórico 6a6b84d09801621df5cc2c8a68f35bd93a6cda0f; Placebo 9.9.2. JAR não relido; paridade binária não comprovada. [Dossiê](../../CORE-GEMS-8.8.0.md).

Peso 100, qualidade .1, constraints default vazio, min_purity cracked, unique true (rejeita inserção repetida desta gema no mesmo item se já houver instância válida). Não é restrição global por jogador. Categoria no namespace apotheosis; multi aplica ambas as linhas, não cria duas gemas.

## Ativação, custos e estado

Inserção SocketingRecipe/SocketHelper com slot vazio/inválido, categoria/pureza compatíveis e eventos de validação. Consumo nativo da gema na receita; helper cria cópia, não debita entrada diretamente. Componentes gem/purity/sockets/socketed_gems persistentes. Um bônus por categoria; pureza discreta, não StepFunction/nível de afixo. Gema solta não despacha bônus. [Cadeia causal](../../CORE-GEMS-8.8.0.md).

## Parâmetros stock

| Categoria | Recurso | Operação/unidade | Cracked | Chipped | Flawed | Normal | Flawless | Perfect |
|---|---|---|---:|---:|---:|---:|---:|---:|
| melee_weapon,trident,bow | apothic_attributes:crit_chance | ADD_VALUE | 0.05 | 0.15 | 0.25 | 0.35 | 0.4 | 0.5 |
| leggings,boots (multi) | minecraft:generic.armor_toughness | ADD_MULTIPLIED_TOTAL | 0.1 | 0.15 | 0.175 | 0.225 | 0.275 | 0.35 |
| leggings,boots (multi) | minecraft:generic.movement_speed | ADD_MULTIPLIED_TOTAL | -0.025 | -0.05 | -0.075 | -0.1 | -0.125 | -0.15 |
| helmet | apothic_attributes:arrow_velocity | ADD_MULTIPLIED_TOTAL | 0.075 | 0.15 | 0.25 | 0.375 | 0.425 | 0.5 |
| shield | apothic_attributes:dodge_chance | ADD_VALUE | 0.01 | 0.02 | 0.04 | 0.06 | 0.08 | 0.1 |

D/A/CD = ticks/amplificador zero-based/ticks; — = inelegível, não zero. Valores de atributos são modificadores, não totais finais.

## Consumidores e condições

- **melee_weapon,trident,bow / apothic_attributes:crit_chance:** AA LivingIncomingDamageEvent HIGH usa source.getEntity LivingEntity e ausência CANNOT_CRITICALLY_STRIKE. Enquanto RNG<=C e K>1: C--, adiciona D0*(K-1), K*=.85. Base .05 [0,10]. [Consumidor](../../affixes/melee/attribute/intricate.md).
- **leggings,boots (multi) / minecraft:generic.armor_toughness:** AA default R=min(.02*T,.6) reduz eficácia de shred/pierce; não entra diretamente em a/(a+X), fórmula custom possível. [Consumidor](../../affixes/shield/attribute/steel_touched.md).
- **leggings,boots (multi) / minecraft:generic.movement_speed:** Locomoção, aceleração e atrito de solo e ramos aquáticos, não velocidade universal de voo/projétil. [Consumidor](../../affixes/armor/attribute/windswept.md).
- **helmet / apothic_attributes:arrow_velocity:** AA join multiplica vetor inicial, marker evita repetição; dano de flecha depende de velocidade no impacto, tridente usa fórmula própria. [Consumidor](../../affixes/ranged/attribute/streamlined.md).
- **shield / apothic_attributes:dodge_chance:** AA dodge(LivingIncomingDamageEvent) HIGH servidor: directEntity Player dentro de ENTITY_INTERACTION_RANGE ou Mob no melee range; cancela se isDodging. dodge(ProjectileImpactEvent) HIGH exige EntityHitResult LivingEntity e cancela impacto sem checar distância. isDodging resemeia RNG por UUID.hashCode e tickCount, nextFloat<=atributo, base 0 [0,1]; rolagens do mesmo tick não independentes. Não cobre dano ambiental arbitrário. [AttributeEvents.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/impl/AttributeEvents.java) · [ALCombatRules.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/api/ALCombatRules.java) · [ALObjects.java](https://github.com/Shadows-of-Fire/Apothic-Attributes/blob/686361b2c7b0e76bf4158890bb8a2e42ef805622/src/main/java/dev/shadowsoffire/apothic_attributes/api/ALObjects.java).

Atributos passivos no portador conforme grupo de slots. Dano, cura, alcance, estado, owner e CD descritos onde aplicáveis. Sem AOE, summons, mana ou cast próprios. Custos de uso, mitigação e movimento são nativos; não duplicar pipeline.

## Validação

Reproduzir pela revisão, blob e mapa de pureza/categorias; seguir consumidores e dispatch. Configuração efetiva, extras de datapack, JAR e QA não verificados. PINNED_SOURCE_WITH_RELEASE_SHA_ONLY / NO_MUTATION / NOT_VERIFIED / NOT_TESTED.
