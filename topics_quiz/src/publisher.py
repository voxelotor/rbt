#!/usr/bin/env python

import rospy
from geometry_msgs.msg import Twist


def callback_comenzi(mesaj_viteza_rbt):
    global RotiRbt
    RotiRbt.publish(mesaj_viteza_rbt)


rospy.init_node('robot_publisher_node')
RotiRbt = rospy.Publisher('/cmd_vel', Twist, queue_size=1)
rbt_comenzi = rospy.Subscriber('/comenzi_robot', Twist, callback_comenzi)
rospy.loginfo("Publisher a pornit...")
rospy.spin()

