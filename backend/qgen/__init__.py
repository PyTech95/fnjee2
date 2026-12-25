"""Practice questions written as "families": one kind of textbook problem, written once by hand (wording, formula,
common wrong answers, worked solution, figure) and produced with different numbers, names and settings.

    cd backend && python -m qgen.build bank_packs/fnjee-practice-2026-12.zip      builds the pack, checks every question

core.py   the engine: numbers as printed text, options, question types per exam, the checks
fig.py    figures drawn to scale as SVG
m9.py … bio.py   the families, by subject and class

Rules the families keep to:
  * every answer is computed, and the worked solution must reach the printed answer (core.make checks it);
  * things from daily life keep to values they can have — core.MOVERS for vehicles and people, sensible heights,
    prices and sizes — because "a scooter moving at 100 m/s" is right arithmetic and at once looks machine-made;
  * plain text only (no LaTeX; the app prints the text as it is), Unicode for ², ₂, √, π, ×, −;
  * the pack repeats no question the bank already has (build.existing_keys).
The build gives the same zip every time. After changing a family, build the pack again and run
tests/test_practice_pack.py (one test compares the pack in the repo with what the families make).
"""
