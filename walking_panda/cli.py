from . import panda
import argparse

def cli():
    parser = argparse.ArgumentParser(prog="walking_panda")
    # Existing argument
    parser.add_argument("--no-rotate", help="Suppress Rotation", action="store_true", default=False)

    args = parser.parse_args()

    walking = panda.WalkingPanda(**vars(args))
    walking.run()
