#!/usr/bin/env python3
"""LTA 0.4.15 continuity and package gate. Static checks only; not a Unity compiler."""
import argparse, hashlib, json, re, subprocess, sys, zipfile, os
from pathlib import Path
sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[1]
PROJECT = ROOT / 'LTA_Unity_Project'
sys.path.insert(0, str(ROOT / 'tools'))
from verify_release import check_csharp

def sha(data): return hashlib.sha256(data).hexdigest()
def archive_files(path):
    result = {}
    with zipfile.ZipFile(path) as z:
        if z.testzip() is not None: raise ValueError(f'CRC failure in {path}')
        for name in z.namelist():
            if name.endswith('/'): continue
            parts = Path(name).parts
            rel = Path(*parts[1:]).as_posix() if len(parts) > 1 else parts[0]
            result[rel] = sha(z.read(name))
    return result

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--parent-archive', type=Path, required=True)
    ap.add_argument('--snapshot', type=Path)
    ap.add_argument('--archive', type=Path)
    args = ap.parse_args()
    passed, failed = 0, []
    def check(ok, label):
        nonlocal passed
        if ok: passed += 1; print('PASS | ' + label)
        else: failed.append(label); print('FAIL | ' + label)
    try:
        manifest = json.loads((ROOT/'PROJECT_CONTINUITY_MANIFEST.json').read_text(encoding='utf-8'))
        release = json.loads((ROOT/'RELEASE_MANIFEST_0.4.15.json').read_text(encoding='utf-8'))
        baseline = json.loads((ROOT/'BASELINE_FILE_HASHES_0.4.14.json').read_text(encoding='utf-8'))
        comparison = json.loads((ROOT/'BASELINE_COMPARISON_0.4.14_TO_0.4.15.json').read_text(encoding='utf-8'))
        check(True, 'release, continuity, baseline and comparison JSON parse')
    except Exception as exc:
        check(False, 'manifest parsing: ' + str(exc)); return 1
    parent_hash = sha(args.parent_archive.read_bytes())
    parent_files = archive_files(args.parent_archive)
    check(parent_hash == manifest['source_parent']['sha256'] == baseline['archive_sha256'] == release['parent_archive_sha256'], 'parent SHA-256 agrees across manifests')
    check(len(parent_files) == baseline['archive_entries'], f'parent archive has {len(parent_files)} valid file entries')
    check(baseline['files'] == parent_files, 'baseline hashes exactly match all parent archive files')
    current = {p.relative_to(ROOT).as_posix(): sha(p.read_bytes()) for p in ROOT.rglob('*') if p.is_file()}
    missing = sorted(set(parent_files)-set(current))
    changed = sorted(k for k in parent_files.keys() & current.keys() if parent_files[k] != current[k])
    added = sorted(set(current)-set(parent_files))
    check(not missing and comparison['parent_paths_missing'] == [] and comparison['deleted_parent_files'] == 0, 'zero parent files deleted')
    check(changed == comparison['parent_files_changed'], f'changed parent files match comparison ({len(changed)})')
    check(added == comparison['new_files'], f'new files match comparison ({len(added)})')
    check(comparison['parent_file_count'] == len(parent_files) and comparison['parent_files_unchanged_count'] == len(parent_files)-len(changed), 'parent counts in comparison are accurate')
    check(manifest['release'] == release['release'] == '0.4.15' and manifest['source_parent']['release'] == '0.4.14', 'release 0.4.15 directly follows 0.4.14')
    check(manifest['continuity_policy']['parent_file_deletions_allowed_by_default'] == 0, 'zero-deletion continuity policy remains enabled')
    sums_ok, sum_count = True, 0
    for line in (ROOT/'SHA256SUMS.txt').read_text(encoding='utf-8').splitlines():
        if not line.strip() or line.startswith('#'): continue
        match = re.match(r'^([0-9a-f]{64})  (.+)$', line)
        if not match: sums_ok = False; break
        digest, rel = match.groups(); target = ROOT/rel; sum_count += 1
        if not target.is_file() or sha(target.read_bytes()) != digest: sums_ok = False; break
    check(sums_ok and sum_count == len(current)-1, f'internal SHA-256 inventory validates ({sum_count} files)')
    listed = [x.strip() for x in (ROOT/'FILE_INVENTORY_0.4.15.txt').read_text(encoding='utf-8').splitlines() if x.strip()]
    check(set(listed) == set(current), f'file inventory covers release tree ({len(listed)} entries)')
    cs = sorted(PROJECT.rglob('*.cs')); errors=[]
    for f in cs: errors.extend(check_csharp(f))
    check(len(cs) == 58, f'58 C# files found ({len(cs)})')
    check(not errors, f'C# lexical/delimiter/preprocessor scan ({len(errors)} errors)')
    selftest = (PROJECT/'Assets/AUREX/Editor/AurexCoreSystemsSelfTest.cs').read_text(encoding='utf-8')
    assertions = len(re.findall(r'\bCheck\s*\([^;]*\)\s*;\s*passed\+\+\s*;', selftest, re.S))
    check(assertions == 173, '173 Unity Editor assertions are defined (not executed)')
    session = (PROJECT/'Assets/AUREX/Core/Runtime/AurexSessionService.cs').read_text(encoding='utf-8')
    entry = (PROJECT/'Assets/AUREX/Core/Runtime/AurexRuntimeEntry.cs').read_text(encoding='utf-8')
    save_service = next((PROJECT/'Assets').rglob('AurexSaveService.cs')).read_text(encoding='utf-8')
    check('lta_wallet_v1.json' in session and 'AurexSaveStore.TryLoad(WalletSaveFile' in session, 'wallet loads from its dedicated persistent file')
    check('PersistWallet();' in session.split('public void AddCredits',1)[1].split('public bool TrySpendCredits',1)[0], 'credit rewards persist immediately')
    check('PersistWallet();' in session.split('public bool TrySpendCredits',1)[1].split('public void SetCredits',1)[0], 'purchases persist immediately')
    check('session.Initialize();' in entry, 'wallet loads during runtime initialization')
    check('schemaVersion = 8' in save_service, 'main player save schema remains v8')
    suites = [('tools/test_recovery_features.py',57),('tools/test_drive_loop_0412.py',45),('tools/test_world_expansion_0413.py',33),('tools/test_first_playable_0414.py',34),('tools/test_wallet_persistence_0415.py',16)]
    for rel, number in suites:
        proc = subprocess.run([sys.executable, str(ROOT/rel)], cwd=ROOT, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1'})
        ok = proc.returncode == 0 and f'Ran {number} tests' in proc.stdout and 'OK' in proc.stdout
        check(ok, f'{rel}: {number}/{number}')
        if not ok: print(proc.stdout[-2500:])
    check(release['verification']['python_tests_passed'] == 185 and release['verification']['python_tests_total'] == 185, 'release manifest records 185 Python tests')
    check(release['verification']['unity_compile_executed'] is False and release['verification']['play_mode_executed'] is False and release['verification']['android_build_executed'] is False, 'manifest does not claim unrun Unity or Android stages')
    if args.snapshot:
        try:
            snap_files = archive_files(args.snapshot)
            check(snap_files == parent_files, 'pre-edit snapshot contains byte-identical parent file set')
            side = Path(str(args.snapshot)+'.sha256')
            check(side.is_file() and side.read_text().split()[0] == sha(args.snapshot.read_bytes()), 'snapshot SHA-256 sidecar matches')
        except Exception as exc: check(False, 'snapshot verification: '+str(exc))
    if args.archive:
        try:
            release_files = archive_files(args.archive)
            check(release_files == current, 'release ZIP extracts to exact release-tree bytes')
            side = Path(str(args.archive)+'.sha256')
            check(side.is_file() and side.read_text().split()[0] == sha(args.archive.read_bytes()), 'release ZIP SHA-256 sidecar matches')
        except Exception as exc: check(False, 'release archive verification: '+str(exc))
    print(f'RELEASE GATE: {passed} passed; {len(failed)} failed.')
    return 0 if not failed else 1

if __name__ == '__main__': raise SystemExit(main())
