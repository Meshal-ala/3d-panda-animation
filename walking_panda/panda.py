from math import pi, sin, cos
from direct.showbase.ShowBase import ShowBase
from direct.task import Task
from direct.actor.Actor import Actor


class WalkingPanda(ShowBase):
    def __init__(self, no_rotate=False, scale=1.0):
        ShowBase.__init__(self)


        # Load the environment model.
        self.scene = self.loader.loadModel("models/environment")
        self.scene.reparentTo(self.render)
        self.scene.setScale(0.25, 0.25, 0.25)
        self.scene.setPos(-8, 42, 0)

        # Add the spinCameraTask procedure to the task manager.
        if no_rotate == False:
            self.taskMgr.add(self.spinCameraTask, "SpinCameraTask")


        # Load and transform the panda actor.
        self.pandaActor1 = Actor("models/panda-model",
                                 {"walk": "models/panda-walk4"})
        self.pandaActor1.setScale(scale * 0.005, scale * 0.005, scale * 0.005)
        self.pandaActor1.reparentTo(self.render)
        # Loop its animation.
        self.pandaActor1.loop("walk")


    def spinCameraTask(self, task):
        angleDegrees = task.time * 6.0
        angleRadians = angleDegrees * (pi / 180.0)
        self.camera.setPos(20 * sin(angleRadians), -20.0 * cos(angleRadians), 3)
        self.camera.setHpr(angleDegrees, 0, 0)
        return Task.cont
