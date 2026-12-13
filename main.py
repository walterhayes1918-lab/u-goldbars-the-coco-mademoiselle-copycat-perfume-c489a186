import os
text = """Citrus-Rose Rollerball (an original blend inspired by Coco Mademoiselle's public notes)

You need: a clean 10 ml glass rollerball bottle, perfumer's alcohol (or 190-proof grain alcohol), a pipette, and these oils.
Top: 6 drops bergamot FCF (furanocoumarin-free, so it won't react in sunlight), 4 drops sweet orange.
Heart: 5 drops rose, 4 drops jasmine, 2 drops lychee fragrance oil.
Base: 3 drops patchouli, 1 drop vetiver, 3 drops vanilla, 2 drops white musk fragrance oil.

1. Add the base oils to the bottle first, then the heart, then the top — heaviest to lightest keeps the bright citrus from flashing off while you work.
2. Fill to the shoulder with alcohol, cap, and roll gently between your palms for 30 seconds. Don't shake; bubbles cloud it.
3. Rest it in a dark drawer for 7 days, rolling once a day. The patchouli and musk need that week to stop shouting over the rose.
4. Patch-test on your inner wrist and wait a day before wearing. Apply to pulse points, never on broken skin, and keep it away from eyes and flames.

What you get: a sparkling orange-bergamot opening, a rosy jasmine heart with a lychee lift, and a soft patchouli-vanilla-musk dry-down that lasts 4-6 hours. Too sharp? Add 1 drop of vanilla. Too sweet? Add 1 drop of vetiver. Make one change at a time and write it on the label — that notebook is how a copycat becomes your own perfume."""
with open(os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "."), "entry.txt"), "w") as f:
    f.write(text + "\n")
