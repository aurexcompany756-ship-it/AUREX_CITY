# Batch31 character refinement patch

Apply this patch after reconstructing and applying the nine-part Batch31 V1 overlay in `../PATCH_GZIP_B64/`.

File: `CHARACTER_HAND_EYE_DETAIL_FIX.patch`
Size: 2,843 bytes
SHA-256: `0befd7f66157f2a9d02aa1edb00200602dba133b0849db341646968559a82c54`

It adds the sclera layer under both irises and fixes finger segment scaling by parenting digits to an unscaled hand-detail root, rather than to the scaled palm primitive.

Reproduction has been tested from a clean Batch30 base: apply V1, then this standard-context patch. The final character builder and its source-contract test match the unified Batch31 source byte-for-byte.
