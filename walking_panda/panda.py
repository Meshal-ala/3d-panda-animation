from math import pi, sin, cos
from direct.showbase.ShowBase import ShowBase
from direct.task import Task
from direct.actor.Actor import Actor


class WalkingPanda(ShowBase):
    def __init__(self, no_rotate=False, scale=1.0, background='grey', secondPanda=False, pandaColour=None,
                 playAudio=False):
        ShowBase.__init__(self)

        # Panda Colour
        if pandaColour is None:
            pandaColour = [1.0, 1.0, 1.0, 1.0]

        # Set the background color.
        self.setBackgroundColor(self._get_color(background))

        # Load the environment model.
        self.scene = self.loader.loadModel("models/environment")
        self.scene.reparentTo(self.render)
        self.scene.setScale(0.25, 0.25, 0.25)
        self.scene.setPos(-8, 42, 0)

        # Load sound.
        if playAudio == True:
            self.audio = self.loader.loadSfx("Audio.mp3")
            self.audio.setLoop(True)
            self.audio.play()

        # Add the spinCameraTask procedure to the task manager.
        if no_rotate == False:
            self.taskMgr.add(self.spinCameraTask, "SpinCameraTask")


        # Load and transform the panda actor.
        self.pandaActor1 = Actor("models/panda-model",
                                 {"walk": "models/panda-walk4"})
        self.pandaActor1.setScale(scale * 0.005, scale * 0.005, scale * 0.005)
        self.pandaActor1.setColor(*pandaColour)
        self.pandaActor1.reparentTo(self.render)
        # Loop its animation.
        self.pandaActor1.loop("walk")

        # Add Second Panda.
        if secondPanda:
            self.secondPanda = Actor("models/panda-model",
                                     {"walk": "models/panda-walk4"})
            self.secondPanda.setScale( scale * 0.005, scale * 0.005, scale * 0.005)
            self.secondPanda.reparentTo(self.render)
            self.secondPanda.setPos(5, 0, 0)
            # Loop its animation.
            self.secondPanda.loop("walk")



    def _get_color(self, colour_name):
        colors = {
            'white': (1, 1, 1, 1),
            'black': (0, 0, 0, 1),
            'red': (1, 0, 0, 1),
            'green': (0, 1, 0, 1),
            'blue': (0, 0, 1, 1),
            'grey': (0.5, 0.5, 0.5, 1)
        }
        return colors.get(colour_name, (1, 1, 1, 1))

    def spinCameraTask(self, task):
        angleDegrees = task.time * 6.0
        angleRadians = angleDegrees * (pi / 180.0)
        self.camera.setPos(20 * sin(angleRadians), -20.0 * cos(angleRadians), 3)
        self.camera.setHpr(angleDegrees, 0, 0)
        return Task.cont

