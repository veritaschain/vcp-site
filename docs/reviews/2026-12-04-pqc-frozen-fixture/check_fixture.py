#!/usr/bin/env python3
"""Recheck this one synthetic fixture; not a general COSE/conformance verifier.

Original review: verification-results.json. --bundle is optional: without it,
only the public, key-independent signing inputs are reconstructed.
The received producer ZIP is not redistributed with this publication.
"""
import argparse
import hashlib
import json
import subprocess
import tempfile
import zipfile
from datetime import datetime, timezone
from pathlib import Path


def digest(data):
    return hashlib.sha256(data).hexdigest()


def head(major, value):
    if value < 24:
        return bytes([(major << 5) | value])
    if value < 256:
        return bytes([(major << 5) | 24, value])
    if value < 65536:
        return bytes([(major << 5) | 25]) + value.to_bytes(2, 'big')
    raise ValueError('Value exceeds the bounds of this fixture checker')


def bstr(data):
    return head(2, len(data)) + data


def require(condition, message):
    if not condition:
        raise ValueError(message)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--bundle', type=Path)
    parser.add_argument('--openssl', default='openssl')
    parser.add_argument('--report', type=Path,
                        default=Path(__file__).with_name('verification-results.json'))
    args = parser.parse_args()
    original_bytes = args.report.read_bytes()
    original = json.loads(original_bytes)
    source = b'Outerprise synthetic evidence v1\n'
    # These two ASCII members need no general-purpose JCS implementation.
    payload = json.dumps({'profile': 'outerprise-migration-v1', 'sha256': digest(source)},
                         sort_keys=True, separators=(',', ':')).encode('ascii')
    require(len(source) == 33 and len(payload) == 113, 'Unexpected source/payload length')
    cases = [('ed25519', 'legacy', bytes.fromhex('a10132'), 132, 64, 188),
             ('mldsa87', 'pq', bytes.fromhex('a1013831'), 133, 4627, 4753)]
    inputs = {}
    result = {'checked_utc': datetime.now(timezone.utc).isoformat(),
              'record_type': 'publication_recheck_not_original_execution',
              'original_report_sha256': digest(original_bytes),
              'source_sha256': digest(source), 'source_length_bytes': len(source),
              'payload_length_bytes': len(payload), 'algorithms': {},
              'scope': 'One fixed synthetic fixture only; no cross-library interoperability, '
                       'signer authority, SCITT receipt, production or general conformance assessment.'}
    for name, stem, protected, input_size, sig_size, envelope_size in cases:
        signing_input = b'\x84\x6aSignature1' + bstr(protected) + b'\x40' + bstr(payload)
        require(len(signing_input) == input_size, name + ': signing input length')
        require(digest(signing_input) == original['algorithms'][name]['signing_input_sha256'],
                name + ': signing input digest')
        inputs[name] = signing_input
        result['algorithms'][name] = {'encoding': 'MATCH', 'signing_input_length_bytes': input_size,
                                      'signing_input_sha256': digest(signing_input)}
    if not args.bundle:
        result['frozen_artifacts'] = 'NOT_ASSESSED: supply the matching producer ZIP with --bundle'
        print(json.dumps(result, indent=2))
        return
    bundle_bytes = args.bundle.read_bytes()
    require(digest(bundle_bytes) == original['archive_sha256'], 'Archive digest differs from reviewed ZIP')
    result['archive_sha256'] = digest(bundle_bytes)
    with zipfile.ZipFile(args.bundle) as archive:
        manifest = archive.read('pqc/SHA256SUMS').decode('ascii')
        entries = []
        for line in manifest.splitlines():
            if not line.strip():
                continue
            expected, filename = line.split(maxsplit=1)
            filename = filename.lstrip('*')
            require('/' not in filename and '\\' not in filename and filename not in ('.', '..'),
                    'Unexpected manifest filename')
            value = archive.read('pqc/' + filename)
            require(digest(value) == expected, 'Manifest mismatch: ' + filename)
            entries.append({'file': filename, 'sha256': expected, 'match': True})
        require(sorted(entries, key=lambda x: x['file']) ==
                sorted(original['bundle_manifest'], key=lambda x: x['file']), 'Manifest entries changed')
        result['manifest_entries_matched'] = len(entries)
        result['author_check_py_executed'] = False
        result['earlier_xml_used_as_rules'] = False
        version = subprocess.run([args.openssl, 'version'], text=True, capture_output=True, check=True)
        result['openssl'] = version.stdout.strip()
        result['provider'] = 'default'
        with tempfile.TemporaryDirectory(prefix='pqc-fixture-') as tmp:
            temp = Path(tmp)
            for name, stem, protected, input_size, sig_size, envelope_size in cases:
                record = original['algorithms'][name]
                key = archive.read('pqc/' + stem + '.pem')
                signature = archive.read('pqc/' + stem + '.sig')
                envelope = archive.read('pqc/' + stem + '.cbor')
                require(key.startswith(b'-----BEGIN PUBLIC KEY-----'), 'Expected a public test key')
                require(digest(key) == record['public_key_file_sha256'], name + ': public key digest')
                require(len(signature) == sig_size, name + ': signature length')
                reconstructed = b'\xd2\x84' + bstr(protected) + b'\xa0' + bstr(payload) + bstr(signature)
                require(len(envelope) == envelope_size and reconstructed == envelope,
                        name + ': complete tagged envelope differs')
                require(digest(envelope) == record['envelope']['sha256'], name + ': envelope digest')
                (temp / 'public.pem').write_bytes(key)
                (temp / 'signature.bin').write_bytes(signature)
                (temp / 'input.bin').write_bytes(inputs[name])
                mutated = inputs[name][:-1] + bytes([inputs[name][-1] ^ 1])
                (temp / 'mutated.bin').write_bytes(mutated)
                base = [args.openssl, 'pkeyutl', '-verify', '-provider', 'default', '-pubin',
                        '-rawin', '-inkey', 'public.pem', '-sigfile', 'signature.bin']
                if name == 'mldsa87':
                    base += ['-pkeyopt', 'message-encoding:1', '-pkeyopt', 'context-string:']
                positive = subprocess.run(base + ['-in', 'input.bin'], cwd=temp, text=True, capture_output=True)
                require(positive.returncode == 0 and 'Signature Verified Successfully' in positive.stdout,
                        name + ': positive signature check failed: ' + positive.stderr)
                negative = subprocess.run(base + ['-in', 'mutated.bin'], cwd=temp, text=True, capture_output=True)
                require(negative.returncode == 1 and 'Signature Verification Failure' in negative.stdout,
                        name + ': mutation check did not reject as expected')
                result['algorithms'][name].update({
                    'frozen_signature': 'PASS', 'signature_length_bytes': sig_size,
                    'complete_tagged_envelope': 'MATCH', 'envelope_length_bytes': envelope_size,
                    'envelope_sha256': digest(envelope), 'negative_control': 'REJECTED',
                    'changed_offset_zero_based': len(mutated) - 1,
                    'original_byte': inputs[name][-1], 'mutated_byte': mutated[-1],
                    'positive_returncode': positive.returncode, 'negative_returncode': negative.returncode})
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
