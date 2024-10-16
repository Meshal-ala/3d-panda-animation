
from . import panda
import argparse

def cli():
    parser = argparse.ArgumentParser(prog="walking_panda")
    # Existing argument
    parser.add_argument("--no-rotate", help="Suppress Rotation", action="store_true", default=False)

    # New command line options
    parser.add_argument("--scale", help="Changing the size of Panda", type=float, default=1.0)

    parser.add_argument("--background", help="Set the background color of the environment", type=str,
                        default="grey")

    parser.add_argument("--secondPanda", help="Adding second panda", action="store_true", default=False)

    args = parser.parse_args()

    walking = panda.WalkingPanda(**vars(args))
    walking.run()