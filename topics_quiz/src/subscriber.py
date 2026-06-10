#!/usr/bin/env python

import rospy
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan


def callback_laser(mesajRBT):
    global pub_comenzi
    moveRBT = Twist()
    
    DistantaFata = mesajRBT.ranges[0]
    DistantaStanga = mesajRBT.ranges[90]    
    DistantaDreapta = mesajRBT.ranges[270] 
   
    if DistantaFata > 1.0:
        moveRBT.linear.x = 0.2
        moveRBT.angular.z = 0.0
    elif DistantaFata < 1.0:
        moveRBT.linear.x = 0.0 
        moveRBT.angular.z = 0.5

    if DistantaDreapta < 1.0:
        moveRBT.linear.x = 0.0
        moveRBT.angular.z = 0.5

    if DistantaStanga < 1.0:
        moveRBT.linear.x = 0.0
        moveRBT.angular.z = -0.5

    pub_comenzi.publish(moveRBT)


rospy.init_node('laser_subscriber_node')
pub_comenzi = rospy.Publisher('/comenzi_robot', Twist, queue_size=1)
sub_laser = rospy.Subscriber('/scan', LaserScan, callback_laser)
rospy.loginfo("Subscriber a pornit...")
rospy.spin()
