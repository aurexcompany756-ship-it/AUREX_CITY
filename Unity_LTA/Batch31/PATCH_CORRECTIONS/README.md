# Batch31 character refinement patch

Apply this patch after reconstructing and applying the nine-part Batch31 V1 overlay in `../PATCH_GZIP_B64/`.

File: `CHARACTER_HAND_EYE_DETAIL_FIX.patch`
Size: 3,915 bytes
SHA-256: `7e7c777de49712729d134be8a273e5a109c85db65f1ac71c68b00c432f788a23`

It adds the sclera layer under both irises and fixes finger segment scaling by parenting the digits to an unscaled hand-detail root, rather than to the scaled palm primitive.

Reproduction has been tested from a clean Batch30 base: V1 overlay, then this patch, results in exact byte-for-byte matches for the final character builder and the character recovery test.
