# Batch31 source recovery from GitHub

This folder contains the original Batch31 source overlay V1 as gzip-compressed Base64 text chunks.

## Step 1 — reconstruct V1
Concatenate in this exact order:
- PART_000_A.txt
- PART_000_B.txt
- PART_001.txt
- PART_002.txt
- PART_003.txt
- PART_004.txt
- PART_005.txt
- PART_006.txt
- PART_007.txt

Then decode/decompress:
`cat PART_000_A.txt PART_000_B.txt PART_001.txt PART_002.txt PART_003.txt PART_004.txt PART_005.txt PART_006.txt PART_007.txt | tr -d '\n' | base64 -d | gzip -d > BATCH_31_SOURCE_OVERLAY_V1.patch`

V1 patch SHA-256:
`3a2d4269b79e9c8c63118ab31c9cf64ca8d679b2656c683dd53b58cbb854928c`
V1 patch size: 79,734 bytes.

## Step 2 — apply the follow-up character refinement
After applying the V1 overlay to an exact Batch30 source project, apply:
`../PATCH_CORRECTIONS/CHARACTER_HAND_EYE_DETAIL_FIX.patch`

Correction SHA-256:
`7e7c777de49712729d134be8a273e5a109c85db65f1ac71c68b00c432f788a23`
Correction size: 3,915 bytes.

The correction adds visible sclera layers under the irises and gives fingers a neutral-scale parent so the hand mesh's 0.12 scale is not inherited by finger segments.

## Reproduction result
PASS: Batch30 -> V1 overlay -> hand/eye correction patch. The final character builder and its source-contract tests match the unified Batch31 project byte-for-byte.

The full unified project ZIP remains the complete delivery, containing all assets, scenes, world geometry, textures and historical recovery archives. The GitHub branch stores the split source overlay plus this correction, not the 242 MB binary ZIP.
