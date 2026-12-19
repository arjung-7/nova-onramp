import rclpy, socket, math

from geometry_msgs.msg import Twist
from turtlesim.msg import Pose
from rclpy.node import Node

class MoveToGoal(Node):
    def __init__(self):
        super().__init__('move_to_goal')
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.sock.bind(("0.0.0.0", 5005))
        self.sock.setblocking(False)
        self.mouse = (0.5, 0.5)
        self.vel_pub_ = self.create_publisher(Twist, 'turtle1/cmd_vel', 10)
        self.pose_sub = self.create_subscription(Pose, 'turtle1/pose', self.pose_callback, 10)
        self.pose = Pose()
        self.timer = self.create_timer(0.05, self.update)

    def pose_callback(self, msg):
        self.pose = msg

    def update(self):
        try:
            while True:
                data, _ = self.sock.recvfrom(64)
                fx, fy = data.decode().split(",")
                self.mouse = (float(fx), float(fy))
        except BlockingIOError:
            pass

        goal_x = self.mouse[0] * 11.088
        goal_y = (1 - self.mouse[1]) * 11.088
        curr_x = self.pose.x
        curr_y = self.pose.y

        distance = math.sqrt((goal_x - curr_x) ** 2 + (goal_y - curr_y) ** 2)
        lin_v = 0.5*distance

        vel_msg = Twist()

        if distance>0.1:
            angle = math.atan2(goal_y - curr_y, goal_x - curr_x)
            normal_angle = math.atan2(math.sin(angle - self.pose.theta), math.cos(angle - self.pose.theta))
            vel_msg.linear.x = lin_v
            vel_msg.angular.z = 2*normal_angle

        self.vel_pub_.publish(vel_msg)

def main(args=None):
    rclpy.init(args=args)
    go_to = MoveToGoal()
    rclpy.spin(go_to)
    rclpy.shutdown()

if __name__ == "__main__":
    main()