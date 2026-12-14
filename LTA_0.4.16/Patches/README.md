# LTA 0.4.16 source patch

File: 0.4.15-to-0.4.16-playable-core.patch.gz
SHA-256: 1c1578160c2ca69d231e99f89a3a0a2b2210b644c66e17291851f3c3f703e8fa

The archive contains the unified source and test patch for the 0.4.15 -> 0.4.16 transition.

On a machine with the 0.4.15 source checkout:
```sh
gzip -dc 0.4.15-to-0.4.16-playable-core.patch.gz > 0.4.15-to-0.4.16-playable-core.patch
git apply --check 0.4.15-to-0.4.16-playable-core.patch
git apply 0.4.15-to-0.4.16-playable-core.patch
```

This is a source delta, not a complete Unity project archive. The full release ZIP is a separate artifact.
