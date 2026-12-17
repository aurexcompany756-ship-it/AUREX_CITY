# LTA Batch 31 recovery index

Release: Unified Batch 31
Project: LTA — Legends Through Adventures
Engine: AUREX Engine
Unity: 6000.7.0f1

## Recovery policy
- Batch 28 remains an immutable historical archive.
- Batch 29 remains an immutable historical archive.
- Batch 30 is the cumulative source baseline for Batch 31.
- Batch 31 adds the facial-expression driver and retains all Batch 30 character customization, hair dynamics, harbour interiors, practice range and weapon-training systems.
- Never overwrite historical release archives.

## Verified archive fingerprints
- Batch 28 SHA-256: 938cded74d263dd1835220611be98e7a4cd390a4a80340d17b28e37462558766
- Batch 29 SHA-256: e58e79d657e0cf1ea276e6334b16576fd6e436edcd5002f25f048015cab75bb0
- Batch 31 SHA-256: 696a78554bdc8033cb9590d1e8c49d5338c5f7ab1fb5eb6f5aa07d7e8e3b8641

## Batch 31 validation
- Python tests: 290 passed
- ZIP CRC: PASS
- Unity Editor compile: NOT RUN
- Play Mode: NOT RUN
- Android APK: NOT BUILT
- Device test: NOT RUN

## Important upload status
This branch currently stores the recovery index only. The 169 MB Batch 31 binary archive has NOT been uploaded as GitHub binary parts yet. The archive remains available as the verified ChatGPT delivery artifact. Do not treat this index as a complete GitHub mirror.

## Next binary-part layout
When uploaded, use immutable files named:
- releases/batch31/part-001-of-005
- releases/batch31/part-002-of-005
- releases/batch31/part-003-of-005
- releases/batch31/part-004-of-005
- releases/batch31/part-005-of-005

Each part must have a SHA-256 entry in a completed parts manifest before calling the GitHub mirror complete.
