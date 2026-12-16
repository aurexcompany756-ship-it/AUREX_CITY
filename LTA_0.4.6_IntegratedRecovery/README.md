# LTA 0.4.6 Integrated Recovery

Based on the exact 0.4.5 parent archive. Apply `Patches/0.4.5-to-0.4.6-integrated.patch.gz` at the repository root after extracting the parent archive. The patch adds four streamable greybox districts, dynamic per-wheel load transfer, and durable wallet persistence. Save Schema remains v5.

Unity target: 6000.7.0f1. The patch was tested against a clean 0.4.5 extraction: 9/9 patched source files became byte-identical to the release source. This branch does not contain the 0.4.5 binary parent archive; retain the separately supplied recovery bundle.

Unity compilation, Play Mode, APK and device testing remain pending.