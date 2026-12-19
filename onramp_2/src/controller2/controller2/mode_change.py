import rclpy
from rclpy.node import Node
from controller_interfaces.msg import Chase

class Change(Node):
    def __init__(self):
        super().__init__('npc')
        self.publisher = self.create_publisher(Chase, 'chasemode', 10)
        self.chasing = True
        self.i = 0
        self.timer = self.create_timer(1.0, self.update)

    def update(self):
        self.i += 1
        if self.i >= 10:
            if self.i % 10 == 0:
                self.chasing = not self.chasing

        mode = Chase()
        mode.chasemode = self.chasing
        self.publisher.publish(mode)

def main(args=None):
    rclpy.init(args=args)
    node = Change()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()
