package dev.gustavopere.blackarcana.integration.rpg;

import java.util.Collection;
import java.util.Map;
import java.util.concurrent.atomic.AtomicInteger;
import net.minecraft.server.level.ServerPlayer;

/**
 * Stand-in for the RPG Skill Tree classes that {@link ReflectiveRpgSkillTreeBridge} reflects on.
 *
 * <p>Every public member below copies the name and signature of the real member, as read from
 * neoforge-rpg-skilltree main d487474 (mod_version 1.0.0-alpha.6-dev). The classes live under
 * different names and are reached only through the bridge's class resolver, so they never shadow
 * the real {@code dev.gustavopere.rpgskilltree} packages on the shared test classpath. Drift in the
 * real mod is therefore not detected here; the Skill Tree repository carries the matching
 * consumer-contract test.</p>
 *
 * <p>Deliberately absent: {@code PlayerProgressionRuntime.get(ServerPlayer)}, the accessor that
 * can write a migrated attachment on first touch. The bridge must work without it.</p>
 */
public final class FakeRpgSkillTree {
    static final AtomicInteger CORE_QUERIES = new AtomicInteger();
    static final AtomicInteger PUBLIC_QUERIES = new AtomicInteger();
    static final AtomicInteger MASTERY_AWARDS = new AtomicInteger();

    private FakeRpgSkillTree() { }

    static void reset() {
        CORE_QUERIES.set(0);
        PUBLIC_QUERIES.set(0);
        MASTERY_AWARDS.set(0);
    }

    /** dev.gustavopere.rpgskilltree.core.AttributeId */
    public enum AttributeId {
        STRENGTH("strength"),
        INTELLIGENCE("intelligence"),
        DETERMINATION("determination");

        private final String serializedId;

        AttributeId(String serializedId) {
            this.serializedId = serializedId;
        }

        public String serializedId() {
            return serializedId;
        }
    }

    /** dev.gustavopere.rpgskilltree.core.AttributeRanks */
    public static final class AttributeRanks {
        private final Map<AttributeId, Long> ranks;

        AttributeRanks(Map<AttributeId, Long> ranks) {
            this.ranks = Map.copyOf(ranks);
        }

        public long rank(AttributeId attribute) {
            return ranks.getOrDefault(attribute, 0L);
        }
    }

    /** dev.gustavopere.rpgskilltree.core.CoreProgressionQuerySnapshot (record components used by the bridge) */
    public static final class CoreSnapshot {
        private final long level;
        private final AttributeRanks attributeRanks;

        CoreSnapshot(long level, AttributeRanks attributeRanks) {
            this.level = level;
            this.attributeRanks = attributeRanks;
        }

        public long level() {
            return level;
        }

        public AttributeRanks attributeRanks() {
            return attributeRanks;
        }
    }

    static CoreSnapshot canonicalCore() {
        return new CoreSnapshot(7L, new AttributeRanks(Map.of(
            AttributeId.INTELLIGENCE, 4L,
            AttributeId.DETERMINATION, 2L)));
    }

    /** dev.gustavopere.rpgskilltree.runtime.CorePlayerProgressionRuntime */
    public static final class CoreRuntime {
        private CoreRuntime() { }

        public static CoreSnapshot queryProgression(ServerPlayer player) {
            CORE_QUERIES.incrementAndGet();
            return canonicalCore();
        }
    }

    /** dev.gustavopere.rpgskilltree.core.MasteryAward */
    public static final class MasteryAward {
        public MasteryAward(String laneId, int experience, String sourceId) { }
    }

    /** dev.gustavopere.rpgskilltree.runtime.PlayerProgressionRuntime (award surface only) */
    public static final class PlayerRuntime {
        private PlayerRuntime() { }

        public static Object awardMastery(ServerPlayer player, Collection<MasteryAward> awards) {
            MASTERY_AWARDS.addAndGet(awards.size());
            return null;
        }
    }

    /** dev.gustavopere.rpgskilltree.core.QuestProgressionSnapshot (record components used by the bridge) */
    public static final class QuestSnapshot {
        private final CoreSnapshot core;
        private final Map<String, Long> masteryExperience;

        QuestSnapshot(CoreSnapshot core, Map<String, Long> masteryExperience) {
            this.core = core;
            this.masteryExperience = masteryExperience;
        }

        public CoreSnapshot core() {
            return core;
        }

        public Map<String, Long> masteryExperience() {
            return masteryExperience;
        }
    }

    /** dev.gustavopere.rpgskilltree.api.RpgQuestProgressionApi, CONTRACT_VERSION 1 */
    public static final class QuestApi {
        public static final int CONTRACT_VERSION = 1;

        private QuestApi() { }

        public static QuestSnapshot query(ServerPlayer player) {
            PUBLIC_QUERIES.incrementAndGet();
            return new QuestSnapshot(canonicalCore(), Map.of("black_arcana:casting", 30L, "fire", 250L));
        }
    }

    /** The same API on a future incompatible contract revision. */
    public static final class QuestApiV2 {
        public static final int CONTRACT_VERSION = 2;

        private QuestApiV2() { }

        public static QuestSnapshot query(ServerPlayer player) {
            PUBLIC_QUERIES.incrementAndGet();
            return new QuestSnapshot(canonicalCore(), Map.of());
        }
    }

    /** A public API whose query throws, as an internal failure in the RPG mod would. */
    public static final class ThrowingQuestApi {
        public static final int CONTRACT_VERSION = 1;

        private ThrowingQuestApi() { }

        public static QuestSnapshot query(ServerPlayer player) {
            PUBLIC_QUERIES.incrementAndGet();
            throw new IllegalStateException("simulated RPG failure");
        }
    }

    /**
     * A public API reporting Mastery XP that does not fit Black Arcana's int projection. The value
     * is 2^32 + 5, so a truncating cast would silently yield a plausible positive 5.
     */
    public static final class OversizedMasteryQuestApi {
        public static final int CONTRACT_VERSION = 1;

        private OversizedMasteryQuestApi() { }

        public static QuestSnapshot query(ServerPlayer player) {
            PUBLIC_QUERIES.incrementAndGet();
            return new QuestSnapshot(canonicalCore(), Map.of("fire", 4_294_967_301L));
        }
    }
}
