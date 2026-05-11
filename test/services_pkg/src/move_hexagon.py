#! /usr/bin/env python3
import rospy
from math import sqrt
from sensor_msgs.msg import LaserScan
from nav_msgs.msg import Odometry
from geometry_msgs.msg import Twist
from services_pkg.srv import CustomServMess, CustomServMessResponse
import tf

def my_callback(request):
    response = CustomServMessResponse()
    verif = make_hexagon(0.25)

    if not verif:
        print('Error! An obstacle was found.')
        response.success = False

    else:
        response.success = True
    return response
    


def new_distance(init_pos):
    crt_odom = rospy.wait_for_message('/odom', Odometry, timeout=1)
    crt_position = crt_odom.pose.pose.position
    distance = sqrt((crt_position.x - init_pos.x) * (crt_position.x - init_pos.x) +
                   (crt_position.y - init_pos.y)*(crt_position.y - init_pos.y))
    return distance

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


import tf

def get_current_yaw():
    # Wait for the current odometry message
    data = rospy.wait_for_message('/odom', Odometry, timeout=1)
    
    # Convert Quaternion to Euler angles
    orientation_list = [data.pose.pose.orientation.x, 
                        data.pose.pose.orientation.y, 
                        data.pose.pose.orientation.z, 
                        data.pose.pose.orientation.w]
    (roll, pitch, yaw) = tf.transformations.euler_from_quaternion(orientation_list)
    return yaw

def turn_precise(angle_deg):
    target_rad = angle_deg * (3.14159 / 180.0)
    start_yaw = get_current_yaw()
    current_yaw = start_yaw
    
    # Set rotation speed
    vel.linear.x = 0.0
    vel.angular.z = -0.5  # Negative for right turn, positive for left
    
    while abs(current_yaw - start_yaw) < abs(target_rad):
        pub.publish(vel)
        current_yaw = get_current_yaw()
        
    # Stop the robot
    vel.angular.z = 0.0
    pub.publish(vel)
    print(f"Turned {angle_deg} degrees")
    

def make_hexagon(dist):
    ok = 1
    for i in range(6):
        vel.linear.x = 0.1
        vel.angular.z = 0.0 # Ensure no rotation while moving straight
        terminate = move_straight(dist)
        
        if not terminate: 
            ok = 0
            break 
        else:
            # Replace your old loop with this:
            turn_precise(60) 
            
    vel.linear.x = 0.0
    return ok




vel = Twist()  # Create a var of type Twist
vel.linear.x = 0.1  # Move the robot with a linear velocity in the x axis
vel.angular.z = 0.0

rospy.init_node('turtlebot_make_hexagon')
my_service = rospy.Service('/move_in_hexagon', CustomServMess, my_callback)
pub = rospy.Publisher('/cmd_vel', Twist, queue_size=1)

rospy.spin()
