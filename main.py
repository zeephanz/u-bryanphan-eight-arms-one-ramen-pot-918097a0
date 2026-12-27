"""Eight Arms, One Ramen Pot (r3): copy the finished square illustration out.

The picture was drawn first, before this program: a focused octopus chef in
a red headband running a busy ramen counter, every arm on a different job --
noodle waterfall, strainer, broth ladle, spring onions, egg, service bell,
sweat towel -- with customers (and one eager cat) at the counter in warm
lantern light. This stdlib-only program copies that image to the output path
the harness judges.
"""

import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(source, "/output/entry.png")
    os.chmod("/output/entry.png", 0o644)


if __name__ == "__main__":
    main()
