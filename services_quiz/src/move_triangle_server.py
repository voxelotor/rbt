#! /usr/bin/env python3

import rospy
from math import sqrt
import time
from sensor_msgs.msg import LaserScan
from nav_msgs.msg import Odometry
from geometry_msgs.msg import Twist
from services_pkg.srv import CustomServMess, CustomServMessResponse

def my_callback(request):
    response = CustomServMessResponse()
    
    success_status = True
    for _ in range(request.repetition):
        verif = make_triangle(request.side)
        if not verif:
            print('Error! An obstacle was found.')
            success_status = False
            break 

    response.success = success_status
    return response

def new_distance(init_pos):
    crt_odom = rospy.wait_for_message('/odom', Odometry, timeout=1)
    crt_position = crt_odom.pose.pose.position
    distance = sqrt((crt_position.x - init_pos.x) * (crt_position.x - init_pos.x) +
                   (crt_position.y - init_pos.y)*(crt_position.y - init_pos.y))

def move_straight(dist):
    init_odom = rospy.wait_for_message('/odom', Odometry, timeout=1)
    init_position = init_odom.pose.pose.position
    ok = 1
    while dist > new_distance(init_position):
        pub.publish(vel)
        scan_inf = rospy.wait_for_message('/scan', LaserScan, timeout=1)
        if(scan_inf.ranges[90] < 0.2):
            vel.linear.x = 0.0
            print('The robot faced an obstacle')
            ok = 0
            break
    vel.linear.x = 0.0 
    if ok: print('The robot moved straight for 20cm')
    return ok
            

def make_triangle(dist):
    ok = 1
    for i in range(3):
        vel.linear.x = 0.1
        terminate = move_straight(dist)
        if not terminate: ok = 0

        else:
            vel.angular.z = 2.094395
            print('120 degree turn')
            turn_time = 2.0  
            start_turn = rospy.get_time()
            
            while rospy.get_time() - start_turn < turn_time:
                pub.publish(vel)
                rospy.sleep(0.1)
                
            vel.angular.z = 0
            pub.publish(vel)
            rospy.sleep(1)
    return ok 

vel = Twist()

rospy.init_node('diffbot_make_triangle')
my_service = rospy.Service('/move_in_triangle', CustomServMess, my_callback)
pub = rospy.Publisher('/cmd_vel', Twist, queue_size=1)

print("Service /move_in_triangle is ready.")
rospy.spin()
