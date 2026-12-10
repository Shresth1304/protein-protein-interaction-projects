#!/usr/bin/env python3
"""Step 0 - fetch a PDB complex, pick the interacting chain pair, and clean it.

Produces, in the working directory:
    complex.pdb    receptor chain first, ligand chain second (used by all later steps)
    receptor.pdb   receptor chain alone
    ligand.pdb     ligand chain alone
    system.json    what was chosen (chains, counts) - read by later steps

Chain selection:
    - If config sets receptor_chain / ligand_chain, those are used.
    - Otherwise the pair of protein chains with the most inter-chain heavy-atom
      contacts (< 5 A) is chosen automatically, and the larger chain is called
      the receptor.

Cleaning: keep one model, standard amino acids only, altloc 'A'/first, strip
waters, ions, ligands and hydrogens (GROMACS pdb2gmx re-adds hydrogens).

Usage:
    python 00_fetch_clean.py --config ../config.yaml --workdir run/
    python 00_fetch_clean.py --pdb 1BRS --workdir run/          # override config
"""
import argparse
import itertools
import json
import os
import sys
import urllib.request

from Bio.PDB import PDBParser, PDBIO, Select, NeighborSearch
from Bio.PDB.Polypeptide import is_aa

RCSB = "https://files.rcsb.org/download/{}.pdb"


def load_config(path):
    if not path or not os.path.exists(path):
        return {}
    import yaml
    with open(path) as fh:
        return yaml.safe_load(fh) or {}


def fetch(pdb_id, dest):
    if os.path.exists(dest):
        return dest
    url = RCSB.format(pdb_id.upper())
    print(f"Downloading {url}")
    urllib.request.urlretrieve(url, dest)
    return dest


def protein_chains(model):
    """Return {chain_id: [standard-aa residues]} for chains with >= 20 residues."""
    out = {}
    for chain in model:
        res = [r for r in chain if is_aa(r, standard=True)]
        if len(res) >= 20:
            out[chain.id] = res
    return out


def count_contacts(res_a, res_b, cutoff=5.0):
    atoms_b = [a for r in res_b for a in r if a.element != "H"]
    if not atoms_b:
        return 0
    ns = NeighborSearch(atoms_b)
    n = 0
    for r in res_a:
        for a in r:
            if a.element == "H":
                continue
            if ns.search(a.coord, cutoff):
                n += 1
    return n


def pick_pair(chains, cfg):
    rec = cfg.get("receptor_chain")
    lig = cfg.get("ligand_chain")
    if rec and lig:
        if rec not in chains or lig not in chains:
            sys.exit(f"Configured chains {rec}/{lig} not found. Present: {list(chains)}")
        return rec, lig
    print("Auto-detecting the interacting chain pair by inter-chain contacts...")
    best, best_n = None, -1
    for a, b in itertools.combinations(chains, 2):
        n = count_contacts(chains[a], chains[b])
        print(f"  {a}-{b}: {n} contacting atoms")
        if n > best_n:
            best, best_n = (a, b), n
    if best is None or best_n <= 0:
        sys.exit("No contacting chain pair found.")
    a, b = best
    # Larger chain = receptor.
    return (a, b) if len(chains[a]) >= len(chains[b]) else (b, a)


class ChainClean(Select):
    def __init__(self, chain_id):
        self.chain_id = chain_id

    def accept_model(self, model):
        return model.id == 0

    def accept_chain(self, chain):
        return chain.id == self.chain_id

    def accept_residue(self, residue):
        return is_aa(residue, standard=True) and residue.id[0] == " "

    def accept_atom(self, atom):
        if atom.element == "H":
            return False
        # Biopython uses ' ' (space) for no altloc; keep that or the first ('A').
        return atom.altloc in (" ", "", "A")


def write_chain(structure, chain_id, path):
    io = PDBIO()
    io.set_structure(structure)
    io.save(path, ChainClean(chain_id))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config")
    ap.add_argument("--pdb", help="PDB id (overrides config pdb_id)")
    ap.add_argument("--workdir", default="run")
    args = ap.parse_args()

    cfg = load_config(args.config)
    pdb_id = args.pdb or cfg.get("pdb_id", "1BRS")
    os.makedirs(args.workdir, exist_ok=True)

    raw = fetch(pdb_id, os.path.join(args.workdir, f"{pdb_id.upper()}.pdb"))
    structure = PDBParser(QUIET=True).get_structure(pdb_id, raw)
    model = structure[0]

    chains = protein_chains(model)
    if len(chains) < 2:
        sys.exit(f"Need >= 2 protein chains, found {list(chains)}")
    rec, lig = pick_pair(chains, cfg)
    print(f"\nReceptor = chain {rec} ({len(chains[rec])} res), "
          f"Ligand = chain {lig} ({len(chains[lig])} res)")

    rec_path = os.path.join(args.workdir, "receptor.pdb")
    lig_path = os.path.join(args.workdir, "ligand.pdb")
    cpx_path = os.path.join(args.workdir, "complex.pdb")
    write_chain(structure, rec, rec_path)
    write_chain(structure, lig, lig_path)

    # complex.pdb = receptor then ligand (chain order matters for later steps).
    with open(cpx_path, "w") as out:
        for p in (rec_path, lig_path):
            with open(p) as fh:
                for line in fh:
                    if line.startswith(("ATOM", "TER")):
                        out.write(line)
        out.write("END\n")

    info = {"pdb_id": pdb_id.upper(), "receptor_chain": rec, "ligand_chain": lig,
            "receptor_residues": len(chains[rec]), "ligand_residues": len(chains[lig])}
    with open(os.path.join(args.workdir, "system.json"), "w") as fh:
        json.dump(info, fh, indent=2)
    print(f"\nWrote complex.pdb, receptor.pdb, ligand.pdb, system.json to {args.workdir}/")


if __name__ == "__main__":
    main()
