# Perfect cuboid — coupled movement research release

**Status: partial proof and exact equivalent certificate; unrestricted problem open.**

- `PROOF.md`: self-contained derivation of the new coupled system and reconstruction, including the remaining global quantifier.
- `coupled.py`: one exact candidate kernel; `--movement q k m n` and `--certificate q k m n d e h f g l t`.
- `local_coupled.py`: finite local diagnostic with common scale and simultaneous constraints.
- `receipt.json`, `replay.json`, `tests.txt`, `test_coupled.py`: fresh executable evidence.
- Bank 16 archive, with Banks 01–15 nested and unchanged. Bank 15 archive also copied separately because the inherited Bank 16 runtime expects it adjacent to the source. Inherited Python modules are byte-identical to Bank 16.

Run `python coupled.py > fresh.json`, compare `fresh.json` to `receipt.json`, and run `python -m unittest -v test_coupled`. Python standard library only. A WITNESS is accepted only after direct verification of all seven lengths. The diagnostic default is not a universal decision procedure. The tested residual remains UNRESOLVED. No protected NEW K provenance or historical K9 correspondence is asserted.
