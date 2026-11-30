#!/usr/bin/env python3
"""Exercise offline updates; on Windows run the real Windows PowerShell5.1 installer."""
import copy
import hashlib
import io
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
import zipfile

from fetch_minotaur_baseline import RemoteZip, extract_baseline
from minotaur_updates import (VERSION, build_update, digest_file, index_identity, make_baseline, plan_update,
                              read_json, resolve_index, safe_relative, validate_index, write_json)


def pack(folder, package, data, compression=zipfile.ZIP_STORED):
    identity = hashlib.sha256(data).hexdigest()
    name = package + '.core-' + identity[:16] + '.zip'
    path = folder / 'packs' / name
    path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(path, 'w', compression=compression) as archive:
        archive.writestr('content.bin', data)
    return {'id': package + '.core', 'package': package,
            'mount': '/engine' if package == 'engine' else '/worlds/' + package,
            'file': name, 'size': path.stat().st_size, 'sha256': digest_file(path), 'content_id': identity}


def release(root, version, *, engine=b'old-table', compressed=False, program=b'new-program',
            worlds=('mm6', 'mm7', 'mm8'), languages=()):
    stage, content = root / version / 'stage', root / version / 'content'
    app = stage / 'app' / version
    app.mkdir(parents=True)
    (stage / 'app/current').write_text(version + '\n')
    (app / 'openyamm.exe').write_bytes(program)
    (app / 'OpenYAMM-launcher.exe').write_bytes(b'new-launcher')
    (app / 'runtime').mkdir()
    (app / 'runtime/shader.bin').write_bytes(b'shader')
    # A large unchanged resource makes accidental resource inclusion visible in the ZIP test.
    records = [pack(content, name, engine if name == 'engine' else (name.encode() * (1024 * 512)),
                    zipfile.ZIP_DEFLATED if compressed else zipfile.ZIP_STORED)
               for name in ['engine', *worlds]]
    # A language's optional pack (the full 2.3 base): mounted over the engine's fonts for that language only.
    for language in languages:
        record = pack(content, 'engine', language.encode() * 64)
        record.update(id=f'lang-{language}.engine.fonts', mount='/engine/fonts', language=language)
        renamed = content / 'packs' / f'lang-{language}.{record["file"]}'
        (content / 'packs' / record['file']).rename(renamed)
        record['file'] = renamed.name
        records.append(record)
    index = {'schema': 1, 'profile': 'desktop', 'content_format': 1, 'store': '../../assets/packs',
             'release': version, 'build': 'fixture', 'packs': records}
    write_json(app / 'index.json', index)
    return stage, content, make_baseline(version, 'a' * 40, index)


class Fixture(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary.name)
        self.base_stage, self.base_content, self.base = release(self.root, 'minotaur-1.10', program=b'old')

    def tearDown(self):
        self.temporary.cleanup()

    def update(self, version='minotaur-1.10-new', base=None, **options):
        stage, content, target = release(self.root, version, **options)
        output = self.root / (version + '.zip')
        manifest = build_update(stage, content, base or self.base, 'b' * 40, output,
                                self.root / (version + '-baseline.json'))
        extracted = self.root / (version + '-extracted')
        with zipfile.ZipFile(output) as archive:
            archive.extractall(extracted)
        return manifest, output, next(extracted.iterdir())


class PlannerTests(Fixture):
    def test_program_only_update_omits_all_heavy_packs(self):
        manifest, archive_path, _ = self.update()
        self.assertEqual(len(manifest['reused_packs']), 4)
        self.assertEqual(manifest['changed_packs'], [])
        self.assertLess(archive_path.stat().st_size, 100000)
        with zipfile.ZipFile(archive_path) as archive:
            self.assertFalse(any('/payload/packs/' in n for n in archive.namelist()))

    def test_changed_table_ships_only_engine_pack(self):
        manifest, archive_path, _ = self.update(engine=b'new-table')
        self.assertEqual(manifest['changed_packs'], ['engine.core'])
        with zipfile.ZipFile(archive_path) as archive:
            packs = [n for n in archive.namelist() if '/payload/packs/' in n]
            self.assertEqual(len(packs), 1)
            self.assertIn('engine.core-', packs[0])

    def test_compressor_change_reuses_original_bytes_and_future_base(self):
        manifest, _, _ = self.update(compressed=True)
        self.assertEqual(manifest['changed_packs'], [])
        target = manifest['target']['index']
        resolved = resolve_index(self.base['index'], target, manifest['reused_packs'])
        self.assertNotEqual(target['packs'][1]['sha256'], resolved['packs'][1]['sha256'])
        self.assertEqual(index_identity(target), index_identity(resolved))
        for old, actual in zip(self.base['index']['packs'], resolved['packs']):
            self.assertEqual(old['sha256'], actual['sha256'])

    def test_removal_does_not_include_removed_pack(self):
        # Drop a domain pack, keeping every required world present.
        extra = copy.deepcopy(self.base['index']['packs'][0])
        extra.update(id='engine.extra', file='engine.extra.zip')
        index = copy.deepcopy(self.base['index']); index['packs'].append(extra)
        base = make_baseline('minotaur-old', 'a' * 40, index)
        reused, changed = plan_update(base, self.base)
        self.assertEqual(len(reused), 4)
        self.assertEqual(changed, [])

    def test_reject_same_version_and_corrupt_payload(self):
        with self.assertRaises(ValueError):
            plan_update(self.base, self.base)
        stage, content, _ = release(self.root, 'minotaur-bad', engine=b'new-table')
        next((content / 'packs').glob('engine*')).write_bytes(b'corrupt')
        with self.assertRaises(ValueError):
            build_update(stage, content, self.base, 'b' * 40, self.root / 'bad.zip', self.root / 'bad.json')

    def test_version_names_fit_the_launcher_limit(self):
        # Project Medusa Alpha 0.1 used a 41-character version; the launcher reported app\\current as missing.
        for name in ['minotaur-1.20-c80ebaa9634d-25-1', 'minotaur-medusa-2c1ae605-9999-9', 'minotaur-' + 'a' * 23]:
            with self.subTest(name=name):
                self.assertTrue(VERSION.fullmatch(name))
                make_baseline(name, 'a' * 40, self.base['index'])
        for name in ['minotaur-1.20-medusa-0.1-2c1ae605467a-1-1', 'minotaur-' + 'a' * 24, 'minotaur-a\n']:
            with self.subTest(name=name):
                self.assertFalse(VERSION.fullmatch(name))
                with self.assertRaises(ValueError):
                    make_baseline(name, 'a' * 40, self.base['index'])

    def test_reject_unsafe_paths_missing_world_and_duplicate_files(self):
        for name in ['../settings.ini', '/saves/a', 'C:/x', 'a\\b', 'a/../b', 'CON.txt', 'a./b', 'a /b']:
            with self.subTest(name=name), self.assertRaises(ValueError):
                safe_relative(name)
        bad = copy.deepcopy(self.base['index']);bad['packs'].pop()
        with self.assertRaises(ValueError): validate_index(bad)
        bad = copy.deepcopy(self.base['index']);bad['packs'][1]['file'] = bad['packs'][0]['file'].upper()
        with self.assertRaises(ValueError): validate_index(bad)


class FullBaseTests(unittest.TestCase):
    """The full 2.3 base: MM9 and the languages' optional packs beside the 1.x worlds."""
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary.name)
        self.worlds = ('mm6', 'mm7', 'mm8', 'mm9')
        _, _, self.base = release(self.root, 'minotaur-2.3-base', worlds=self.worlds, languages=('ru', 'zh-cn'))

    def tearDown(self):
        self.temporary.cleanup()

    def test_full_index_validates_and_reuses_every_pack(self):
        validate_index(self.base['index'])
        validate_index(self.base['index'], required={'engine', *self.worlds})
        stage, content, _ = release(self.root, 'minotaur-2.3-next', worlds=self.worlds, languages=('ru', 'zh-cn'))
        manifest = build_update(stage, content, self.base, 'b' * 40, self.root / 'next.zip', self.root / 'next.json')
        self.assertEqual(manifest['changed_packs'], [])
        self.assertEqual(len(manifest['reused_packs']), 7)

    def test_update_from_mm9_base_adds_xeen(self):
        target_worlds = (*self.worlds, 'xeen')
        stage, content, _ = release(self.root, 'minotaur-3.2-next', worlds=target_worlds, languages=('ru', 'zh-cn'))
        manifest = build_update(stage, content, self.base, 'b' * 40, self.root / 'next.zip', self.root / 'next.json')
        self.assertEqual(manifest['changed_packs'], ['xeen.core'])
        self.assertEqual(len(manifest['reused_packs']), 7)

    def test_update_from_xeen_base_adds_hesper(self):
        worlds = (*self.worlds, 'xeen')
        _, _, base = release(self.root, 'minotaur-3.4-base', worlds=worlds, languages=('ru', 'zh-cn'))
        stage, content, _ = release(self.root, 'minotaur-3.6-next', worlds=(*worlds, 'hesper'),
                                    languages=('ru', 'zh-cn'))
        manifest = build_update(stage, content, base, 'b' * 40, self.root / 'next.zip', self.root / 'next.json')
        self.assertEqual(manifest['changed_packs'], ['hesper.core'])
        self.assertEqual(len(manifest['reused_packs']), 8)

    def test_language_is_part_of_a_pack_identity(self):
        other = copy.deepcopy(self.base['index'])
        other['packs'][-1]['language'] = 'de'
        self.assertNotEqual(index_identity(other), index_identity(self.base['index']))
        unlabelled = copy.deepcopy(self.base['index'])
        del unlabelled['packs'][-1]['language']
        self.assertNotEqual(index_identity(unlabelled), index_identity(self.base['index']))

    def test_missing_world_and_bad_language_refused(self):
        without = copy.deepcopy(self.base['index'])
        without['packs'] = [p for p in without['packs'] if p['package'] != 'mm9']
        validate_index(without)
        with self.assertRaises(ValueError):
            validate_index(without, required={'engine', *self.worlds})
        bad = copy.deepcopy(self.base['index'])
        bad['packs'][-1]['language'] = '../ru'
        with self.assertRaises(ValueError):
            validate_index(bad)
        unknown = copy.deepcopy(self.base['index'])
        unknown['packs'][1].update(package='mm10', mount='/worlds/mm10')
        with self.assertRaises(ValueError):
            validate_index(unknown)


class RangeZipTests(Fixture):
    def test_metadata_read_does_not_fetch_heavy_payload(self):
        stream = io.BytesIO()
        with zipfile.ZipFile(stream, 'w', compression=zipfile.ZIP_STORED) as archive:
            with archive.open('OpenYAMM/assets/large.zip', 'w', force_zip64=True) as target:
                target.write(b'x' * (8 * 1024 * 1024))
            archive.writestr('OpenYAMM/app/current', self.base['version'])
            archive.writestr('OpenYAMM/BUILD-REVISION.txt', 'Commit SHA: ' + 'a' * 40 + '\n')
            archive.writestr('OpenYAMM/app/' + self.base['version'] + '/index.json', json.dumps(self.base['index']))
        data = stream.getvalue()
        class MemoryRange(RemoteZip):
            def fetch(self, start, end):
                self.downloaded += end - start + 1
                return data[start:end + 1]
        remote = MemoryRange('not-a-network-url', len(data))
        actual = extract_baseline(remote, self.base['version'], 'a' * 40)
        self.assertEqual(actual['index_identity'], self.base['index_identity'])
        self.assertLess(remote.downloaded, 256 * 1024)
        with self.assertRaises(ValueError):
            extract_baseline(MemoryRange('', len(data)), self.base['version'], 'b' * 40)


@unittest.skipUnless(os.name == 'nt', 'Requires the real Windows PowerShell5.1 installer')
class WindowsInstallerTests(Fixture):
    def setUp(self):
        super().setUp()
        self.install = self.root / 'installed'
        shutil.copytree(self.base_stage, self.install)
        shutil.copytree(self.base_content / 'packs', self.install / 'assets/packs')
        (self.install / 'OpenYAMM.exe').write_bytes(b'old-launcher')
        (self.install / 'settings.ini').write_bytes(b'player-settings')
        (self.install / 'saves').mkdir()
        (self.install / 'saves/precious.oysav').write_bytes(b'player-progress')
        self.shell = shutil.which('powershell.exe')
        self.assertIsNotNone(self.shell)

    def apply(self, directory, success=True, check_only=False, explicit_root=True):
        args = [self.shell, '-NoProfile', '-NonInteractive', '-ExecutionPolicy', 'Bypass', '-File',
                str(directory / 'Apply-MinotaurUpdate.ps1')]
        if explicit_root: args += ['-InstallationRoot', str(self.install)]
        if check_only: args.append('-CheckOnly')
        environment = os.environ.copy()
        # The parent CI shell is PowerShell7. Give the Windows5.1 child its own built-in modules,
        # as it has when started normally by the player's CMD wrapper; do not change the machine.
        environment['PSModulePath'] = str(Path(os.environ['SystemRoot']) / 'System32/WindowsPowerShell/v1.0/Modules')
        result = subprocess.run(args, capture_output=True, timeout=120, env=environment)
        self.assertEqual(result.returncode == 0, success, result.stdout.decode(errors='replace') +
                         result.stderr.decode(errors='replace'))
        self.assertEqual((self.install / 'settings.ini').read_bytes(), b'player-settings')
        self.assertEqual((self.install / 'saves/precious.oysav').read_bytes(), b'player-progress')

    def current(self):
        return (self.install / 'app/current').read_text(encoding='utf-8-sig').strip()

    def test_program_update_and_repeat_preserve_old_version_and_data(self):
        manifest, _, directory = self.update()
        self.apply(directory, check_only=True)
        self.assertEqual(self.current(), self.base['version'])
        self.assertFalse((self.install / 'update').exists())
        self.apply(directory)
        self.assertEqual(self.current(), manifest['target']['version'])
        self.assertEqual((self.install / 'app/previous').read_text().strip(), self.base['version'])
        self.assertTrue((self.install / 'app' / self.base['version'] / 'openyamm.exe').is_file())
        backups = list((self.install / 'backups/minotaur').iterdir())
        self.assertEqual(len(backups), 1)
        self.assertEqual((backups[0] / 'settings.ini').read_bytes(), b'player-settings')
        self.assertEqual((backups[0] / 'saves/precious.oysav').read_bytes(), b'player-progress')
        self.apply(directory)
        self.assertEqual(len(list((self.install / 'backups/minotaur').iterdir())), 1)

    def test_auto_detect_when_unpacked_in_game_root(self):
        manifest, _, directory = self.update()
        shutil.copytree(directory, self.install, dirs_exist_ok=True)
        self.apply(self.install, explicit_root=False)
        self.assertEqual(self.current(), manifest['target']['version'])

    def test_auto_detect_when_unpacked_in_subfolder(self):
        manifest, _, directory = self.update()
        nested = self.install / directory.name
        shutil.copytree(directory, nested)
        self.apply(nested, explicit_root=False)
        self.assertEqual(self.current(), manifest['target']['version'])

    def test_patch_chain_handles_compression_variant_and_changed_table(self):
        first, _, directory = self.update(compressed=True)
        self.apply(directory)
        installed = read_json(self.install / 'app' / self.current() / 'index.json')
        self.assertEqual(installed['packs'][1]['sha256'], self.base['index']['packs'][1]['sha256'])
        second, _, directory = self.update('minotaur-next', base=first['target'], engine=b'changed', compressed=True)
        self.apply(directory)
        self.assertEqual(self.current(), second['target']['version'])

    def test_patch_chain_of_a_full_base_adds_xeen_and_hesper(self):
        # The full 2.3 base has MM9 and a language pack. The first update changes the engine table and adds Xeen.
        worlds, languages = ('mm6', 'mm7', 'mm8', 'mm9'), ('ru',)
        base_stage, base_content, base = release(self.root, 'minotaur-2.3-full', worlds=worlds, languages=languages)
        shutil.rmtree(self.install)
        shutil.copytree(base_stage, self.install)
        shutil.copytree(base_content / 'packs', self.install / 'assets/packs')
        (self.install / 'settings.ini').write_bytes(b'player-settings')
        (self.install / 'saves').mkdir()
        (self.install / 'saves/precious.oysav').write_bytes(b'player-progress')
        manifest, _, directory = self.update('minotaur-3.2-patch', base=base, engine=b'changed',
                                             worlds=(*worlds, 'xeen'), languages=languages)
        self.assertEqual(manifest['changed_packs'], ['engine.core', 'xeen.core'])
        self.apply(directory)
        self.assertEqual(self.current(), 'minotaur-3.2-patch')
        installed = read_json(self.install / 'app' / self.current() / 'index.json')
        self.assertTrue({'mm9', 'xeen'} <= {p['package'] for p in installed['packs']})
        self.assertEqual([p['language'] for p in installed['packs'] if 'language' in p], ['ru'])

        next_manifest, _, next_directory = self.update('minotaur-3.6-patch', base=manifest['target'],
                                                        engine=b'changed', worlds=(*worlds, 'xeen', 'hesper'),
                                                        languages=languages)
        self.assertEqual(next_manifest['changed_packs'], ['hesper.core'])
        self.apply(next_directory)
        self.assertEqual(self.current(), next_manifest['target']['version'])
        installed = read_json(self.install / 'app' / self.current() / 'index.json')
        self.assertTrue({'mm9', 'xeen', 'hesper'} <= {p['package'] for p in installed['packs']})
        self.assertEqual([p['language'] for p in installed['packs'] if 'language' in p], ['ru'])

    def test_wrong_base_refused_before_switch(self):
        _, _, directory = self.update()
        (self.install / 'app/current').write_text('minotaur-unrelated\n')
        shutil.copytree(self.install / 'app' / self.base['version'], self.install / 'app/minotaur-unrelated')
        self.apply(directory, success=False)
        self.assertEqual(self.current(), 'minotaur-unrelated')

    def test_too_long_target_version_refused_before_switch(self):
        # The launcher cannot start a version longer than 32 characters (Project Medusa Alpha 0.1).
        _, _, directory = self.update()
        manifest_path = directory / 'minotaur-update.json'
        manifest = read_json(manifest_path)
        manifest['target']['version'] = 'minotaur-1.20-medusa-0.1-2c1ae605467a-1-1'
        manifest_path.write_text(json.dumps(manifest), encoding='utf-8')
        self.apply(directory, success=False)
        self.assertEqual(self.current(), self.base['version'])
        self.assertFalse((self.install / 'app' / manifest['target']['version']).exists())

    def test_corrupt_reused_resource_refused_then_retry_succeeds(self):
        manifest, _, directory = self.update()
        record = self.base['index']['packs'][1]
        local = self.install / 'assets/packs' / record['file']
        original = local.read_bytes();local.write_bytes(b'broken')
        self.apply(directory, success=False)
        self.assertEqual(self.current(), self.base['version'])
        self.assertFalse((self.install / 'app' / manifest['target']['version']).exists())
        local.write_bytes(original)
        self.apply(directory)

    def test_corrupt_app_payload_refused(self):
        _, _, directory = self.update()
        (directory / 'payload/app/openyamm.exe').write_bytes(b'bad')
        self.apply(directory, success=False)
        self.assertEqual(self.current(), self.base['version'])

    def test_unsafe_payload_path_refused(self):
        _, _, directory = self.update()
        manifest = read_json(directory / 'minotaur-update.json')
        manifest['app_files'][0]['path'] = '../../settings.ini'
        write_json(directory / 'minotaur-update.json', manifest)
        self.apply(directory, success=False)
        self.assertEqual(self.current(), self.base['version'])

    def test_existing_pack_name_collision_does_not_overwrite_old_bytes(self):
        manifest, _, directory = self.update(engine=b'changed-table')
        record = manifest['target']['index']['packs'][0]
        old = self.install / 'assets/packs' / record['file']
        old.write_bytes(b'another-compression-variant')
        self.apply(directory)
        self.assertEqual(old.read_bytes(), b'another-compression-variant')
        installed = read_json(self.install / 'app' / self.current() / 'index.json')
        self.assertNotEqual(installed['packs'][0]['file'], record['file'])

    def test_resume_after_app_directory_staged_before_switch(self):
        manifest, _, directory = self.update()
        target = self.install / 'app' / manifest['target']['version']
        shutil.copytree(directory / 'payload/app', target)
        write_json(target / 'index.json', resolve_index(self.base['index'], manifest['target']['index'],
                                                       manifest['reused_packs']))
        self.apply(directory)
        self.assertEqual(self.current(), manifest['target']['version'])


if __name__ == '__main__':
    unittest.main(verbosity=2)
