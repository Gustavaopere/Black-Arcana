# cataclysm_spellbooks:conjure_ignited_reinforcement

- **Provider:** Cataclysm: Spellbooks (`cataclysm_spellbooks`)
- **Dependência base:** Iron's Spells 'n Spellbooks (`irons_spellbooks`) + L_Ender's Cataclysm (provider-local integration)
- **Classe:** `ConjureIgnitedReinforcement` (`net.acetheeldritchking.cataclysm_spellbooks.spells.*`)
- **ID de registro:** `cataclysm_spellbooks:conjure_ignited_reinforcement` (ResourceLocation `fromNamespaceAndPath("cataclysm_spellbooks","conjure_ignited_reinforcement")` no construtor)
- **Arquivo/artefato:** `cataclysm_spellbooks-1.1.15-1.21.jar` (modlist declara 1.1.14-1.21; JAR físico instalado/inspecionado é 1.1.15-1.21) — SHA1 `2083d49ebb1d222b682f5082e315277a17365342`, SHA256 `46e66d47204a5e4d68e146b23920255d6958a22b10371f7365716b427c75d290`, size `1184270` bytes.
- **Evidência primária:** `scratch/csb-analyses/SpellRegistries.txt` (registro) + `scratch/csb-analyses/classes/ConjureIgnitedReinforcement.txt` (javap -private -c -s -classpath jar).

## 1) Identidade e proveniência
- **Nome/slug:** `conjure_ignited_reinforcement` (path do ResourceLocation). Nome localizado não extraído do lang aqui (NÃO VERIFICADO no JAR de linguagem nesta passada).
- **Registry:** declarado em `SpellRegistries` via `registerSpell` + `new ConjureIgnitedReinforcement()`; field/entry correspondente à família do spell (evidência: SpellRegistries.txt, contagem 59 registros / 59 new).
- **Versão/loader:** MC 1.21.1 / NeoForge (mods.toml: `modId=cataclysm_spellbooks`, `version=1.1.15-1.21`, loader `[1,)`).
- **Relação com 1.1.14:** universo de 59 IDs/59 classes de spell é idêntico ao catálogo 1.1.14 por identidade de registry/name; este contrato foi re-extraído do JAR 1.1.15 físico instalado. Diferença de versão registrada; não presumir bytecode idêntico campo-a-campo sem comparação hash por classe (hashes por classe disponíveis em `scratch/csb-analyses/spells.json` gerado).

## 2) Ativação, condições e fluxo
- **Cast type:** `LONG` (`getCastType()` retorna `CastType.LONG` no bytecode).
- **Hooks observados no bytecode da classe:** nenhum hook padrão detectado por nome (verificar bytecode).
- **Condições/cancelamento:** lógica base de cast/cancelamento delegada ao framework Iron's Spells (AbstractSpell). Guards específicos no spell: nenhum `checkPreCastConditions` declarado na classe (pode herdar padrão); sem `onClientPreCast` declarado.
- **Cooldown base:** 150.0s (DefaultConfig.setCooldownSeconds).
- **Fluxo de execução:** sem `onCast` nominal detectado; fluxo pode usar ticks/other hooks. 

## 3) Efeitos, alvos, área e consequências
- **Entidades/projéteis/objetos criados (nomes de classe detectados):** NENHUMA entidade/projétil óbvio detectado por nome de classe no bytecode (busca nominal; pode haver entidades indiretas) — NÃO VERIFICADO como ausência total.
- **Efeitos de mob vanilla detectados (MobEffects.*):** nenhum MobEffects.* direto no bytecode da classe do spell (busca nominal na classe).
- **Efeitos CS detectados (CSPotionEffectRegistry.*):** nenhum CSPotionEffectRegistry.* direto no bytecode da classe do spell (busca nominal na classe).
- **Teleporte/movimento direto:** não detectado por nome teleportTo/randomTeleport na classe do spell (busca nominal).
- **Dano/cura/controle:** parâmetros numéricos de dano não foram todos extraídos automaticamente; baseSpellPower/spellPowerPerLevel e métodos getDamage/getSpellPower/getMinPower devem ser lidos no bytecode para fórmula exata. sem método `getDamage` nominal declarado (pode usar base ou entidades). 
- **Alvo/área/colisão:** NÃO VERIFICADO em detalhe fino nesta passada (depende de entidades/projéteis e helpers Cataclysm/Irons). Sem evidência de raio/AOE numérico explícito no construtor além de campos acima.

## 4) Parâmetros, fórmulas e custos
- **School:** Fire (SchoolRegistry.FIRE_RESOURCE).
- **Raridade mínima (DefaultConfig):** LEGENDARY.
- **Max level (DefaultConfig):** 3.
- **Mana:** baseManaCost=150, manaCostPerLevel=20; fórmula runtime: `NÃO VERIFICADO` (padrão Iron's quando base+perLevel; confirmar override em bytecode se `custom`).
- **Power:** baseSpellPower=10, spellPowerPerLevel=5; getMinPower=NÃO VERIFICADO; getMaxPower=NÃO VERIFICADO.
- **Cast time:** campo `castTime=80` (unidade/ticks conforme uso do Iron's base; valor declarado no construtor).
- **Cooldown:** 150.0s (DefaultConfig.setCooldownSeconds).
- **Allow loot:** NÃO VERIFICADO (DefaultConfig). **Enabled:** NÃO VERIFICADO. **Can be crafted by:** NÃO VERIFICADO.
- **N/A / limites:** fórmulas de dano final, raio, duração de efeitos aplicados e filtros de alvo exigem leitura adicional de `onCast`/entidades; não inventadas aqui.

## 5) Grafo técnico e evidência
- **Registro:** `SpellRegistries` -> `registerSpell` -> `new ConjureIgnitedReinforcement()`.
- **Construtor/DefaultConfig:** define `spellId` (`cataclysm_spellbooks:conjure_ignited_reinforcement`), school, rarity/maxLevel/cooldown (conforme acima), custos/power/castTime.
- **Métodos relevantes observados:** nenhum hook padrão detectado por nome (verificar bytecode).
- **Evidência (javap excerpt):**
```text
      23: getstatic     #28                 // Field io/redspace/ironsspellbooks/api/spells/SpellRarity.LEGENDARY:Lio/redspace/ironsspellbooks/api/spells/SpellRarity;
      26: invokevirtual #34                 // Method io/redspace/ironsspellbooks/api/config/DefaultConfig.setMinRarity:(Lio/redspace/ironsspellbooks/api/spells/SpellRarity;)Lio/redspace/ironsspellbooks/api/config/DefaultConfig;
      29: getstatic     #38                 // Field io/redspace/ironsspellbooks/api/registry/SchoolRegistry.FIRE_RESOURCE:Lnet/minecraft/resources/ResourceLocation;
      32: invokevirtual #43                 // Method io/redspace/ironsspellbooks/api/config/DefaultConfig.setSchoolResource:(Lnet/minecraft/resources/ResourceLocation;)Lio/redspace/ironsspellbooks/api/config/DefaultConfig;
      35: iconst_3
      36: invokevirtual #47                 // Method io/redspace/ironsspellbooks/api/config/DefaultConfig.setMaxLevel:(I)Lio/redspace/ironsspellbooks/api/config/DefaultConfig;
      39: ldc2_w        #51                 // double 150.0d
      42: invokevirtual #53                 // Method io/redspace/ironsspellbooks/api/config/DefaultConfig.setCooldownSeconds:(D)Lio/redspace/ironsspellbooks/api/config/DefaultConfig;
      45: invokevirtual #57                 // Method io/redspace/ironsspellbooks/api/config/DefaultConfig.build:()Lio/redspace/ironsspellbooks/api/config/DefaultConfig;
      52: bipush        20
      54: putfield      #65                 // Field manaCostPerLevel:I
      57: aload_0
      58: bipush        10
      60: putfield      #69                 // Field baseSpellPower:I
      63: aload_0
```
- **Comandos de reprodução:**
```powershell
& "C:\Program Files\Java\jdk-21.0.12\bin\javap.exe" -private -c -s -classpath "C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\cataclysm_spellbooks-1.1.15-1.21.jar" net.acetheeldritchking.cataclysm_spellbooks.spells.<package>.ConjureIgnitedReinforcement
& "C:\Program Files\Java\jdk-21.0.12\bin\javap.exe" -private -c -s -classpath "C:\Users\gusta\curseforge\minecraft\Instances\Mods\mods\cataclysm_spellbooks-1.1.15-1.21.jar" net.acetheeldritchking.cataclysm_spellbooks.registries.SpellRegistries
```

## 6) Autoria, estado e persistência
- **Owner/caster/alvo:** gerenciado pelo framework Iron's Spells no contexto de cast; entidade/projétil criado pelo spell recebe owner quando o construtor/factory usado aceita caster (NÃO VERIFICADO por instância sem ler corpo de onCast).
- **Estado persistente:** sem evidência de NBT custom próprio na classe do spell; estado de cooldown/cast é do sistema Irons.
- **Client/server:** classe de spell executa no contexto do servidor quando chamada pelo framework; efeitos visuais podem ter caminho cliente (onClientPreCast presente apenas onde listado).

## 7) Interoperabilidade e limites de perk
- **Superfície de perk (conceitual, não hook homologado):** cooldown (`setCooldownSeconds`/getSpellCooldown), custo de mana (baseManaCost/manaCostPerLevel/getManaCost), power/dano (baseSpellPower/spellPowerPerLevel/getMinPower/getDamage), castTime, maxLevel, rarity, school.
- **O que NÃO fazer:** não assumir que campos de DefaultConfig são mutáveis em runtime sem hook seguro; não modificar entidades Cataclysm/Irons sem boundary; não duplicar custo/cooldown/atribuição.
- **Risco:** spells delegam a entidades Cataclysm e utilitários Irons; alterar parâmetros sem entender consumidor pode quebrar balance/autoridade. Hooks mutadores = NÃO VERIFICADOS.

## 8) Validação, limites e próximo passo
- **Validado:** identidade (registry+resource location), classe, school, castType, rarity/maxLevel/cooldown/custos/power/castTime declarados, hooks nominais, presença de entidades/efeitos por nome no bytecode.
- **NÃO VERIFICADO:** fórmulas numéricas finais de dano por spell, raios/AOE/duração exatos, listas completas de alvos/filtros, comportamento de entidades Cataclysm delegadas, interação exata com configs em runtime, paridade 1.1.14 vs 1.1.15 campo-a-campo.
- **Risco remanescente:** versão física instalada é 1.1.15 mas modlist declara 1.1.14; universo de IDs confere, porém contrato numérico foi extraído do 1.1.15. Registrar divergência na ledger/README.
- **Próximo passo:** se necessário aprofundar, descompilar onCast/getDamage por spell e rastrear entidades Cataclysm específicas; reconciliar com artefato 1.1.14 oficial se hash/artefato for obtido.
