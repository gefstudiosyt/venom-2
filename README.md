# Venom: Symbiote Mod (Minecraft Forge 1.12.2)

A Java 8 / ForgeGradle 2.3 project for a Venom-inspired symbiote gameplay mod.

## Requirements

- JDK 8 (Temurin 8 recommended) for Gradle and the game
- Gradle 4.9
- Minecraft Forge `1.12.2-14.23.5.2859`
- ForgeGradle `2.3-SNAPSHOT`
- IntelliJ IDEA or Eclipse

**Compatibility note:** ForgeGradle 2.3 is old and may fail with modern JDKs. Use JDK 8, not JDK 17/21.

## First setup

The wrapper properties are pinned to Gradle 4.9, but this archive does not bundle `gradlew`, `gradlew.bat`, or `gradle-wrapper.jar`. Generate the standard wrapper once using an installed Gradle 4.9:

```bash
gradle wrapper --gradle-version 4.9 --distribution-type bin
```

Commit the generated wrapper scripts and JAR, then run:

```bash
# Windows: gradlew.bat ...
./gradlew setupDecompWorkspace
./gradlew genIntellijRuns   # or: ./gradlew eclipse
./gradlew runClient
```

Build the mod JAR with `./gradlew build`; output is in `build/libs/`.

## Controls

| Key | Action |
|---|---|
| G | Toggle symbiote suit |
| R | Tendril area attack |
| V | Spike burst |
| B | Bite heal |
| N | Mind-control a nearby living mob |
| Left Ctrl | Wall climb while suited and touching a wall |

## Gameplay loop

1. Explore the Overworld; meteor craters can generate away from world spawn.
2. Right-click a Symbiote Core to release a symbiote.
3. Right-click the symbiote to bond with it (only when you are unbonded).
4. Bonding advances through phases over time. Suit use consumes extra hunger; Phase 3 regenerates health.
5. Craft vials and a Containment Vat. Use a filled Symbiote Vial on the vat to store the symbiote, and an Empty Vial to extract it.

## Included systems

- Forge capability with phase/type/suit state, cooldowns, NBT persistence, death cloning, and packet sync
- Venom / Carnage / Anti-Venom bond types
- Suit toggle, HUD readout, wall climbing, hunger cost, Phase 3 regeneration, and whispers
- Tendril AoE, projectile spike burst, bite heal, cooldowns
- Fire weakness and forced suit retraction
- Mob thrall ownership stored in persistent entity NBT and hive highlighting
- Meteor crater world generation, Meteor Rock, and Symbiote Core
- Containment Vat tile entity and vial storage/extraction interactions
- Recipes, language strings, block/item models, loot tables, and included PNG textures

## Known limitations — read before release

- This is a substantial starter implementation, **not a fully polished or build-verified release**. It has not been compiled against ForgeGradle in this environment.
- Tendrils and spikes now use custom directional 3D meshes and dedicated 64x32 texture atlases.
- The player suit now renders as a full third-person player-model layer with standard 64x64 skin UVs, separate Venom/Carnage/Anti-Venom textures, and correct default/slim arm proportions. First-person hand rendering is not yet replaced.
- Entity variant synchronization, advanced Carnage/Anti-Venom-specific abilities, grapple swinging, first-person suit arms, and dedicated-server multiplayer testing remain future polish tasks.
- The PNG textures are included directly in the repository. Run `python tools/generate_textures.py` (with Pillow installed) to regenerate the player suit and projectile atlases.

## GitHub

Create a repository named `venom-mod-1.12.2`, extract this ZIP, and upload the contents of the `venom-mod-1.12.2` folder. Keep `src/`, `build.gradle`, `settings.gradle`, `gradle.properties`, `README.md`, and `.gitignore`. Do not commit generated `.gradle/`, `build/`, `run/`, or IDE caches.
