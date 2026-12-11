package dev.gustavopere.blackarcana.integration.rpg;

import dev.gustavopere.blackarcana.api.ArcanaDecision;
import dev.gustavopere.blackarcana.api.ArcanaIntegrationAvailability;
import dev.gustavopere.blackarcana.api.ArcanaIntegrationCapability;
import java.lang.reflect.Constructor;
import java.lang.reflect.Method;
import java.util.Collection;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.UUID;
import java.util.function.Function;
import net.minecraft.server.level.ServerPlayer;

/**
 * Audited binary adapter for RPG Skill Tree 1.0.0-alpha.6-dev.
 *
 * <p>The RPG project is private/unpublished, so a direct Maven dependency would
 * make Black Arcana builds non-reproducible. Reflection is confined to this
 * adapter and probes the complete method surface before advertising a capability.</p>
 *
 * <p>Three independent surfaces are probed. The hazard query reads the Core query snapshot and
 * the mastery award calls the mastery runtime; both are unchanged. The general {@link #query}
 * reads the public {@code RpgQuestProgressionApi} (contract version
 * {@value #SUPPORTED_QUEST_CONTRACT_VERSION}), which observes the canonical attachment without
 * materializing or migrating it. If that public surface is missing or on another contract
 * version, {@link #query} is denied and {@link ArcanaIntegrationCapability#PROGRESSION_QUERY} is
 * not advertised, while the hazard query and mastery award keep working.</p>
 */
public final class ReflectiveRpgSkillTreeBridge implements RpgSkillTreeBridge {
    private static final String CORE_RUNTIME = "dev.gustavopere.rpgskilltree.runtime.CorePlayerProgressionRuntime";
    private static final String QUERY_SNAPSHOT = "dev.gustavopere.rpgskilltree.core.CoreProgressionQuerySnapshot";
    private static final String ATTRIBUTE_RANKS = "dev.gustavopere.rpgskilltree.core.AttributeRanks";
    private static final String ATTRIBUTE_ID = "dev.gustavopere.rpgskilltree.core.AttributeId";
    private static final String PLAYER_RUNTIME = "dev.gustavopere.rpgskilltree.runtime.PlayerProgressionRuntime";
    private static final String MASTERY_AWARD = "dev.gustavopere.rpgskilltree.core.MasteryAward";
    private static final String QUEST_API = "dev.gustavopere.rpgskilltree.api.RpgQuestProgressionApi";
    private static final String QUEST_SNAPSHOT = "dev.gustavopere.rpgskilltree.core.QuestProgressionSnapshot";

    /** Public quest-integration contract revision this adapter was audited against. */
    static final int SUPPORTED_QUEST_CONTRACT_VERSION = 1;

    private final ArcanaIntegrationAvailability availability;
    private final String version;
    private final String diagnostic;
    private final Function<UUID, ServerPlayer> playerResolver;
    private final Access access;
    private final QueryAccess queryAccess;
    private final String queryDiagnostic;

    private ReflectiveRpgSkillTreeBridge(
        ArcanaIntegrationAvailability availability,
        String version,
        String diagnostic,
        Function<UUID, ServerPlayer> playerResolver,
        Access access,
        QueryAccess queryAccess,
        String queryDiagnostic
    ) {
        this.availability = Objects.requireNonNull(availability, "availability");
        this.version = normalizeVersion(version);
        this.diagnostic = Objects.requireNonNull(diagnostic, "diagnostic");
        this.playerResolver = Objects.requireNonNull(playerResolver, "playerResolver");
        this.access = access;
        this.queryAccess = queryAccess;
        this.queryDiagnostic = Objects.requireNonNull(queryDiagnostic, "queryDiagnostic");
    }

    public static ReflectiveRpgSkillTreeBridge probe(
        boolean modLoaded,
        String version,
        Function<UUID, ServerPlayer> playerResolver
    ) {
        ClassLoader loader = ReflectiveRpgSkillTreeBridge.class.getClassLoader();
        return probe(modLoaded, version, playerResolver, name -> Class.forName(name, false, loader));
    }

    /** Resolves RPG mod classes by name; contract tests substitute stand-ins for the real mod. */
    @FunctionalInterface
    interface ClassResolver {
        Class<?> load(String name) throws ClassNotFoundException;
    }

    static ReflectiveRpgSkillTreeBridge probe(
        boolean modLoaded,
        String version,
        Function<UUID, ServerPlayer> playerResolver,
        ClassResolver classes
    ) {
        Objects.requireNonNull(playerResolver, "playerResolver");
        Objects.requireNonNull(classes, "classes");
        if (!modLoaded) {
            return new ReflectiveRpgSkillTreeBridge(
                ArcanaIntegrationAvailability.MISSING_MOD,
                version,
                "RPG Skill Tree is not loaded",
                playerResolver,
                null,
                null,
                "RPG Skill Tree is not loaded");
        }

        try {
            Class<?> coreRuntime = classes.load(CORE_RUNTIME);
            Class<?> querySnapshot = classes.load(QUERY_SNAPSHOT);
            Class<?> attributeRanks = classes.load(ATTRIBUTE_RANKS);
            Class<?> attributeId = classes.load(ATTRIBUTE_ID);
            Class<?> playerRuntime = classes.load(PLAYER_RUNTIME);
            Class<?> masteryAward = classes.load(MASTERY_AWARD);

            Access access = new Access(
                coreRuntime.getMethod("queryProgression", ServerPlayer.class),
                querySnapshot.getMethod("level"),
                querySnapshot.getMethod("attributeRanks"),
                attributeId,
                attributeId.getMethod("serializedId"),
                attributeRanks.getMethod("rank", attributeId),
                masteryAward.getConstructor(String.class, int.class, String.class),
                playerRuntime.getMethod("awardMastery", ServerPlayer.class, Collection.class));

            QueryAccess queryAccess = null;
            String queryDiagnostic = "";
            try {
                queryAccess = probeQueryAccess(classes);
            } catch (IncompatibleContractException failure) {
                queryDiagnostic = "RPG quest progression contract version " + failure.actual()
                    + " is not supported (expected " + SUPPORTED_QUEST_CONTRACT_VERSION + ")";
            } catch (ReflectiveOperationException | RuntimeException | LinkageError failure) {
                queryDiagnostic = "RPG quest progression API is unavailable: " + failure.getClass().getSimpleName();
            }

            return new ReflectiveRpgSkillTreeBridge(
                ArcanaIntegrationAvailability.AVAILABLE,
                version,
                "",
                playerResolver,
                access,
                queryAccess,
                queryDiagnostic);
        } catch (ReflectiveOperationException | LinkageError failure) {
            String detail = "RPG Skill Tree API probe failed: " + failure.getClass().getSimpleName();
            return new ReflectiveRpgSkillTreeBridge(
                ArcanaIntegrationAvailability.API_INCOMPATIBLE,
                version,
                detail,
                playerResolver,
                null,
                null,
                detail);
        }
    }

    private static QueryAccess probeQueryAccess(ClassResolver classes) throws ReflectiveOperationException {
        Class<?> questApi = classes.load(QUEST_API);
        Class<?> questSnapshot = classes.load(QUEST_SNAPSHOT);
        Class<?> coreSnapshot = classes.load(QUERY_SNAPSHOT);

        int contractVersion = questApi.getField("CONTRACT_VERSION").getInt(null);
        if (contractVersion != SUPPORTED_QUEST_CONTRACT_VERSION) {
            throw new IncompatibleContractException(contractVersion);
        }

        Method query = questApi.getMethod("query", ServerPlayer.class);
        Method core = questSnapshot.getMethod("core");
        Method masteryExperience = questSnapshot.getMethod("masteryExperience");
        if (!questSnapshot.isAssignableFrom(query.getReturnType())) {
            throw new NoSuchMethodException("RpgQuestProgressionApi.query() no longer returns the quest snapshot");
        }
        if (!coreSnapshot.isAssignableFrom(core.getReturnType())) {
            throw new NoSuchMethodException("QuestProgressionSnapshot.core() no longer returns the Core query snapshot");
        }
        return new QueryAccess(query, core, masteryExperience);
    }

    @Override
    public String integrationId() {
        return MOD_ID;
    }

    @Override
    public boolean available() {
        return availability.usable();
    }

    @Override
    public String implementationVersion() {
        return version;
    }

    @Override
    public ArcanaIntegrationAvailability availability() {
        return availability;
    }

    @Override
    public Set<ArcanaIntegrationCapability> capabilities() {
        if (!available()) return Set.of();
        if (queryAccess == null) return Set.of(ArcanaIntegrationCapability.MASTERY_AWARD);
        return Set.of(
            ArcanaIntegrationCapability.PROGRESSION_QUERY,
            ArcanaIntegrationCapability.MASTERY_AWARD);
    }

    @Override
    public String diagnostic() {
        return diagnostic;
    }

    @Override
    public RpgProgressionQuery queryHazardProgression(UUID playerId) {
        Objects.requireNonNull(playerId, "playerId");
        if (!available() || access == null) {
            return RpgProgressionQuery.denied("rpg_integration_unavailable", diagnostic);
        }
        ServerPlayer player = playerResolver.apply(playerId);
        if (player == null) {
            return RpgProgressionQuery.denied("rpg_player_unavailable", "RPG player is not online on this server");
        }
        return hazardProjection(player);
    }

    /** Reflective hazard projection for an already resolved player; split out so contract tests skip the resolver. */
    RpgProgressionQuery hazardProjection(ServerPlayer player) {
        try {
            CoreProjection core = queryCoreProjection(player);
            return RpgProgressionQuery.success(new RpgProgressionSnapshot(
                core.level(),
                core.attributes(),
                Map.of()));
        } catch (ReflectiveOperationException | RuntimeException | LinkageError failure) {
            return RpgProgressionQuery.denied(
                "rpg_hazard_query_failed",
                "RPG hazard progression query failed: " + failure.getClass().getSimpleName());
        }
    }

    @Override
    public RpgProgressionQuery query(UUID playerId) {
        Objects.requireNonNull(playerId, "playerId");
        if (!available() || access == null) {
            return RpgProgressionQuery.denied("rpg_integration_unavailable", diagnostic);
        }
        if (queryAccess == null) {
            return RpgProgressionQuery.denied("rpg_query_api_unavailable", queryDiagnostic);
        }
        ServerPlayer player = playerResolver.apply(playerId);
        if (player == null) {
            return RpgProgressionQuery.denied("rpg_player_unavailable", "RPG player is not online on this server");
        }
        return publicProjection(player);
    }

    /**
     * Reads the public quest progression snapshot for an already resolved player. The public API
     * observes the canonical attachment, so this never bootstraps, migrates or persists RPG state.
     */
    RpgProgressionQuery publicProjection(ServerPlayer player) {
        if (queryAccess == null) {
            return RpgProgressionQuery.denied("rpg_query_api_unavailable", queryDiagnostic);
        }
        try {
            Object snapshot = queryAccess.query().invoke(null, player);
            CoreProjection core = projectCore(queryAccess.core().invoke(snapshot));

            Object rawExperience = queryAccess.masteryExperience().invoke(snapshot);
            if (!(rawExperience instanceof Map<?, ?> rawMap)) {
                throw new IllegalStateException("RPG mastery experience accessor no longer returns Map");
            }
            Map<String, Integer> masteryExperience = new HashMap<>();
            for (Map.Entry<?, ?> entry : rawMap.entrySet()) {
                if (!(entry.getKey() instanceof String lane) || !(entry.getValue() instanceof Number xp)) {
                    throw new IllegalStateException("RPG mastery map contains incompatible entries");
                }
                masteryExperience.put(lane, Math.toIntExact(xp.longValue()));
            }

            return RpgProgressionQuery.success(new RpgProgressionSnapshot(
                core.level(),
                core.attributes(),
                masteryExperience));
        } catch (ReflectiveOperationException | RuntimeException | LinkageError failure) {
            return RpgProgressionQuery.denied(
                "rpg_query_failed",
                "RPG progression query failed: " + failure.getClass().getSimpleName());
        }
    }

    private CoreProjection queryCoreProjection(ServerPlayer player) throws ReflectiveOperationException {
        return projectCore(access.queryProgression().invoke(null, player));
    }

    private CoreProjection projectCore(Object querySnapshot) throws ReflectiveOperationException {
        long level = ((Number) access.level().invoke(querySnapshot)).longValue();
        Object ranks = access.attributeRanks().invoke(querySnapshot);

        Map<String, Long> attributes = new HashMap<>();
        Object[] attributeIds = access.attributeIdClass().getEnumConstants();
        if (attributeIds == null) throw new IllegalStateException("RPG AttributeId is no longer an enum");
        for (Object attributeId : attributeIds) {
            String id = (String) access.attributeSerializedId().invoke(attributeId);
            long rank = ((Number) access.attributeRank().invoke(ranks, attributeId)).longValue();
            if (rank != 0L) attributes.put(id, rank);
        }
        return new CoreProjection(level, Map.copyOf(attributes));
    }

    @Override
    public ArcanaDecision awardMastery(UUID playerId, RpgMasteryAwardSpec award) {
        Objects.requireNonNull(playerId, "playerId");
        Objects.requireNonNull(award, "award");
        if (!available() || access == null) {
            return ArcanaDecision.deny("rpg_integration_unavailable", diagnostic);
        }
        ServerPlayer player = playerResolver.apply(playerId);
        if (player == null) {
            return ArcanaDecision.deny("rpg_player_unavailable", "RPG player is not online on this server");
        }

        try {
            Object nativeAward = access.masteryAwardConstructor().newInstance(
                award.laneId(), award.experience(), award.sourceId());
            access.awardMastery().invoke(null, player, List.of(nativeAward));
            return ArcanaDecision.allow();
        } catch (ReflectiveOperationException | RuntimeException | LinkageError failure) {
            return ArcanaDecision.deny(
                "rpg_mastery_award_failed",
                "RPG mastery award failed: " + failure.getClass().getSimpleName());
        }
    }

    private static String normalizeVersion(String version) {
        if (version == null || version.isBlank()) return "unknown";
        return version.length() > 96 ? version.substring(0, 96) : version;
    }

    private record CoreProjection(long level, Map<String, Long> attributes) {
        private CoreProjection {
            attributes = Map.copyOf(Objects.requireNonNull(attributes, "attributes"));
        }
    }

    /** Public quest-API surface; absent or on another contract version it disables only {@link #query}. */
    private record QueryAccess(Method query, Method core, Method masteryExperience) { }

    private static final class IncompatibleContractException extends ReflectiveOperationException {
        private static final long serialVersionUID = 1L;
        private final int actual;

        private IncompatibleContractException(int actual) {
            super("unsupported RPG quest progression contract version " + actual);
            this.actual = actual;
        }

        private int actual() {
            return actual;
        }
    }

    private record Access(
        Method queryProgression,
        Method level,
        Method attributeRanks,
        Class<?> attributeIdClass,
        Method attributeSerializedId,
        Method attributeRank,
        Constructor<?> masteryAwardConstructor,
        Method awardMastery
    ) { }
}
