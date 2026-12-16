# Batch 31 — compressed source patch recovery

This folder contains a gzip-compressed, Base64-encoded copy of the canonical Batch 31 source overlay patch, split into small text files so each part can be retained as an ordinary GitHub file.

## Reassemble (from this folder)

1. Concatenate in this exact order:
   - PART_000_A.txt
   - PART_000_B.txt
   - PART_001.txt
   - PART_002.txt
   - PART_003.txt
   - PART_004.txt
   - PART_005.txt
   - PART_006.txt
   - PART_007.txt
2. Decode Base64 and decompress gzip:
   `cat PART_000_A.txt PART_000_B.txt PART_001.txt PART_002.txt PART_003.txt PART_004.txt PART_005.txt PART_006.txt PART_007.txt | tr -d '\n' | base64 -d | gzip -d > BATCH_31_SOURCE_OVERLAY.patch`
3. Verify:
   - decoded patch size: 79,734 bytes
   - SHA-256: `3a2d4269b79e9c8c63118ab31c9cf64ca8d679b2656c683dd53b58cbb854928c`
4. Apply only to an exact Batch 30 source baseline, using the guarded applier inside the full Batch 31 ZIP. Its preflight checks parent hashes before it changes any file.

The patch is a source overlay only. It is not a substitute for the full 242 MB unified project ZIP, which contains the models, textures, scenes, terrain data and historical recovery archives.
