"""Reproduce a frozen artifact in isolation, using today's sources with its original lock.

The historical graph is for byte comparison only. Never copy it into the active
workspace, run its binaries, upload them or use it for new release builds.
"""
import argparse
from pathlib import Path
import os
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
# Tree of 98b9ff9be03ee03eeb68488383a21c493db6f405, before the Serde fixes.
REVIEWED_TREE = "74b83784dcd7c21d0a8ed20b19deb68a8af66a06"
ARTIFACTS = {
    "neta-names-v2": "names-mainnet/neta_names_v2_v031.wasm",
    "neta-names-test-token": "names-testnet/neta_names_test_token.wasm",
    "neta-validator-profiles": "names-testnet/neta_validator_profiles.wasm",
    "neta-relay-mailbox": "relay-mainnet/neta_relay_mailbox_v04.wasm",
    "neta-proposal-workshop": "review-candidate/neta_proposal_workshop_v040.wasm",
}


def reproduce(contract):
    expected = ROOT / "assets" / ARTIFACTS[contract]
    lock = f"contracts/{contract}/Cargo.lock"
    historical = subprocess.check_output(["git", "show", f"{REVIEWED_TREE}:{lock}"], cwd=ROOT)
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        shutil.copytree(ROOT / "contracts", root / "contracts", ignore=shutil.ignore_patterns("target"))
        for path in ("scripts/build-wasm.sh", ".cargo/config.toml", "rust-toolchain.toml"):
            (root / path).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / path, root / path)
        (root / lock).write_bytes(historical)
        target = root / "historical-target"
        subprocess.run(["bash", "scripts/build-wasm.sh", contract], check=True, cwd=root,
                       env={**os.environ, "CARGO_TARGET_DIR": str(target)})
        binary = target / "wasm32-unknown-unknown/release" / (contract.replace("-", "_") + ".wasm")
        subprocess.run(["cmp", str(binary), str(expected)], check=True)
    print(f"{contract} matches {expected.name} byte for byte", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("contract", choices=ARTIFACTS)
    reproduce(parser.parse_args().contract)
