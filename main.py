#!/usr/bin/env python3
"""Write one concrete Indonesian recipe (rendang sapi) to /output/entry.txt."""

import os
import stat

RECIPE = """RENDANG SAPI - West Sumatra's beef in coconut and spice

The smell hits first: lemongrass, galangal and toasted coconut fill the kitchen as the beef turns mahogany and the sauce turns to a dark, oily glaze.

For 4: 600g beef chuck, 4cm cubes; 400ml coconut milk; 2 tbsp tamarind water; 3 kaffir lime leaves; 1 lemongrass stalk, bruised; 2cm galangal, sliced; 1 tsp salt; 1 tbsp palm sugar.
Spice paste (blend smooth): 6 dried red chillies, soaked; 5 shallots; 3 garlic cloves; 2cm ginger; 2cm turmeric; 1 tsp coriander; 1/2 tsp cumin.

1. Fry the paste in 2 tbsp oil over medium heat, 5 minutes, until dark and nutty-smelling.
2. Add beef, coconut milk, lemongrass, galangal and lime leaves. Bring to a gentle boil, then low.
3. Simmer uncovered 2 1/2 to 3 hours, stirring every 15 minutes, until the sauce clings and the oil splits.
4. Stir in tamarind and palm sugar; cook 10 minutes more until black-brown and shredding with a fork.
Serve over steamed rice, sauce spooned on top.
"""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as handle:
        handle.write(RECIPE)
    os.replace(tmp_path, OUTPUT_PATH)
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
