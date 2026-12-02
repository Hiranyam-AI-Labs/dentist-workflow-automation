"""Decrypt a project retirement snapshot using the original SSH identity file.

Usage: python restore-server-retirement.py MANIFEST --key-file ORIGINAL_SSH_KEY --output DIRECTORY
Requires the free cryptography package. Decryption produces archives only; no extraction,
database import, container start or server connection is performed automatically.
"""
import argparse
import base64
import hashlib
import json
from pathlib import Path

from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.kdf.hkdf import HKDF


def derive(seed, salt, context):
    """Derive a distinct 256-bit archive key from private identity bytes and public metadata.

    seed is SHA-256 of the original private-key file; salt is random bytes; context
    identifies the project/component. Returns bytes; never logs or persists keys.
    """
    return HKDF(algorithm=hashes.SHA256(),length=32,salt=salt,info=context.encode()).derive(seed)


def decrypt_component(component, directory, seed, destination=None):
    """Authenticate and decrypt one split ciphertext stream, optionally to a new file.

    component is trusted manifest metadata; directory contains numbered ciphertext
    parts; seed is private key material. destination=None verifies without writing.
    Raises for changed parts, invalid tags, plaintext-hash mismatch or an existing file.
    """
    key=derive(seed,base64.b64decode(component['salt']),component['context'])
    decryptor=Cipher(algorithms.AES(key),modes.GCM(base64.b64decode(component['nonce']),base64.b64decode(component['tag']))).decryptor()
    digest=hashlib.sha256();count=0
    handle=Path(destination).open('xb') if destination else None
    try:
        for part in component['parts']:
            # Only direct archive children are accepted; a manifest cannot escape its directory.
            if Path(part['file']).name != part['file']:raise ValueError('Unsafe archive part path')
            part_hash=hashlib.sha256()
            with (directory/part['file']).open('rb') as source:
                while block:=source.read(1024*1024):
                    part_hash.update(block);plain=decryptor.update(block)
                    digest.update(plain);count+=len(plain)
                    if handle:handle.write(plain)
            if part_hash.hexdigest()!=part['sha256']:raise ValueError('Ciphertext digest mismatch')
        final=decryptor.finalize();digest.update(final);count+=len(final)
        if handle:handle.write(final)
        if digest.hexdigest()!=component['plaintext_sha256'] or count!=component['plaintext_bytes']:
            raise ValueError('Authenticated archive content differs from capture')
    finally:
        if handle:handle.close()
    return count


def main():
    """Parse explicit local paths and decrypt archives into a new operator-selected directory.

    No output overwrites are permitted. The original SSH private-key file is required,
    even after key rotation; public keys or a newly generated identity cannot decrypt.
    """
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('manifest',type=Path);parser.add_argument('--key-file',type=Path,required=True)
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args();manifest=json.loads(args.manifest.read_text(encoding='utf-8'))
    seed=hashlib.sha256(args.key_file.read_bytes()).digest();args.output.mkdir(parents=True,exist_ok=True)
    for component in manifest['components']:
        label=component['label']
        if not all(c.isalnum() or c in '-_' for c in label):raise ValueError('Unsafe output label')
        extension='.pgdump' if component.get('format')=='pgdump' else '.tar.gz'
        temporary=args.output/(label+extension+'.partial')
        decrypt_component(component,args.manifest.parent,seed,temporary)
        destination=args.output/(label+extension)
        if destination.exists():raise FileExistsError(destination)
        temporary.rename(destination)
        print('Authenticated archive restored:',destination.name)


if __name__=='__main__':
    # Restore is deliberately a separate local command, never part of deletion.
    main()
