import rclpy, math
from rclpy.node import Node
from controller_interfaces.msg import Chase
from geometry_msgs.msg import Twist
from turtlesim.msg import Pose

class NPCNode(Node):
    def __init__(self):
        super().__init__('npc')
        self.subscriber = self.create_subscription(
            Chase, 'chasemode', self.mode_callback, 10
        )
        self.vel_pub = self.create_publisher(Twist, 'turtle2/cmd_vel', 10)
        self.pose_sub1 = self.create_subscription(Pose, 'turtle1/pose', self.goal_callback, 10)
        self.pose_sub2 = self.create_subscription(Pose, 'turtle2/pose', self.pose_callback, 10)
        self.mode = Chase()
        self.pose = Pose()
        self.goal = Pose()
        self.timer = self.create_timer(0.05, self.update)

    def pose_callback(self, msg):
        self.pose = msg
    def goal_callback(self, msg):
        self.goal = msg
    def mode_callback(self, msg):
        self.mode = msg

    def update(self):
        mode = self.mode.chasemode
        goal_x = self.goal.x
        goal_y = self.goal.y
        curr_x = self.pose.x
        curr_y = self.pose.y

        distance = math.sqrt((curr_x - goal_x)**2 + (curr_y - goal_y)**2)

        vel_msg = Twist()

        if mode:
            if distance > 2:
                angle = math.atan2(goal_y - curr_y, goal_x - curr_x)
                normal_angle = math.atan2(math.sin(angle - self.pose.theta), math.cos(angle - self.pose.theta))
                lin_v = 0.8 * distance
                vel_msg.linear.x = lin_v
                vel_msg.angular.z = 2*normal_angle
        else:
            if distance < 5:
                angle = math.atan2(curr_y - goal_y, curr_x - goal_x)
                normal_angle = math.atan2(math.sin(angle - self.pose.theta), math.cos(angle - self.pose.theta))
                lin_v = 0.8 * (5 - distance)
                vel_msg.linear.x = lin_v
                vel_msg.angular.z = 2 * normal_angle

        self.vel_pub.publish(vel_msg)

def main(args = None):
    rclpy.init(args=args)
    node = NPCNode()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()


