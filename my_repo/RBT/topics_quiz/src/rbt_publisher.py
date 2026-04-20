#!/usr/bin/env python3

import rospy
from sensor_msgs.msg import LaserScan
from geometry_msgs.msg import Twist

class ObstacleAvoider:
    def _init_(self):
        rospy.init_node('obstacle_avoider')

        # Publisher pentru viteze
        self.cmd_pub = rospy.Publisher('/cmd_vel', Twist, queue_size=10)

        # Subscriber pentru laser scan
        self.scan_sub = rospy.Subscriber('/scan', LaserScan, self.scan_callback)

        self.twist = Twist()

    def scan_callback(self, msg):
        ranges = msg.ranges

        # Luăm valori aproximative pentru direcții
        front = min(min(ranges[0:10]), min(ranges[-10:]))   # în față
        right = min(ranges[270:280])                        # dreapta
        left  = min(ranges[80:90])                          # stânga

        # Inițializare
        self.twist.linear.x = 0.0
        self.twist.angular.z = 0.0

        # LOGICA DIN QUIZ
        if front > 1.0:
            # mergi înainte
            self.twist.linear.x = 0.2

        elif front < 1.0:
            # obstacol în față -> stânga
            self.twist.angular.z = 0.5

        elif right < 1.0:
            # obstacol dreapta -> stânga
            self.twist.angular.z = 0.5

        elif left < 1.0:
            # obstacol stânga -> dreapta
            self.twist.angular.z = -0.5

        # Publică comanda
        self.cmd_pub.publish(self.twist)

    def run(self):
        rospy.spin()


if _name_ == '_main_':
    try:
        node = ObstacleAvoider()
        node.run()
    except rospy.ROSInterruptException:
        pass
