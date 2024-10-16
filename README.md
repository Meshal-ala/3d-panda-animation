# CSC1034: Project 1

## Panda3D Walking Panda Project:

This project allows you to visualize a walking panda in a 3D environment using Panda3D. You can customize the 
appearance and behavior of the panda using various command-line options.

## Usage:

To run the project, use the following command:

`python walking_panda.py`.

## Command Line Options:

### Rotation:

`--no-rotate`: To stop the rotation, use the following command:

`python walking_panda.py --no-rotate`.

### Scale:

`--scale=<value>`:To Set the scale of the panda. The default value is 1.0.

`python walking_panda.py --scale 3.0`.

### Background Colour:

`--background <colour>`: Set the background colour of the environment. The default color is `grey`.

`python walking_panda.py --background blue`

### Second Panda:

`--secondPanda`: Enable the display of a second panda in the scene.

`python walking_panda.py --secondPanda`.

#### Panda Colour:

`--pandaColour <R G B A>`: Set the color of the panda in RGBA format. Each value should be a float between `0.0` and 
`1.0`. Default is `[1.0, 1.0, 1.0, 1.0]` (white).

`python walking_panda.py --pandaColour 0.345 0.149 0.541 1.0`.

### Audio:

`--playAudio`: Enable audio playback during the animation.

`python walking_panda.py --playAudio`.

### Multiple Options:

To run the project with multiple options, you can combine them in one command:

`python walking_panda.py --no-rotate --scale 0.4 --background blue --secondPanda --pandaColour 0.345 0.149 0.541 1.0 
--playAudio`.