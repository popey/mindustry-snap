# mindustry-snap

[![mindustry](https://github.com/popey/mindustry-snap/actions/workflows/test-snap-can-build.yml/badge.svg)](https://github.com/popey/mindustry-snap/actions)
[![mindustry](https://snapcraft.io/mindustry/badge.svg)](https://snapcraft.io/mindustry)
[![mindustry](https://snapcraft.io/mindustry/trending.svg?name=0)](https://snapcraft.io/mindustry)

## Mindustry

Mindustry is a hybrid tower-defense sandbox factory game. Create elaborate supply chains of conveyor belts to feed ammo into your turrets, produce materials to use for building, and defend your structures from waves of enemies.

This snap is a community-maintained unofficial build of [Mindustry](https://github.com/Anuken/Mindustry).

[![Get it from the Snap Store](https://snapcraft.io/static/images/badges/en/snap-store-black.svg)](https://snapcraft.io/mindustry)

## Install

Install on any [supported Linux](https://snapcraft.io/docs/installing-snapd) distribution:

```
snap install mindustry
```


## Source identity and updates

The [recipe](snap/snapcraft.yaml) records the selected release version and pins
its official `Mindustry.jar` asset by a versioned URL and SHA-256 checksum.
It does not query “latest” while building or clone an unrelated moving game tree.
The ALSA and desktop helpers are also pinned. Updates must change the recipe's
version, release URL and checksum together after checking the upstream asset.
The installed identity check compares the actual JAR bytes and embedded official
release metadata with that recipe.

CI builds with LXD, reviews the snap, then checks the installed JAR and two
rendered desktop launches in a disposable VM with network plugs disconnected.
Retained screenshots and logs cover startup/reopen, not gameplay or audio.
Stable promotion remains manual.
