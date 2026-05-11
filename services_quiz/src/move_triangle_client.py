#! /usr/bin/env python

import rospy
from services_pkg.srv import CustomServMess, CustomServMessRequest
import sys

rospy.init_node('triangle_service_client')
rospy.wait_for_service('/move_in_triangle')
move_triangle_service = rospy.ServiceProxy('/move_in_triangle', CustomServMess)
request_object = CustomServMessRequest()

request_object.side = 0.5        
request_object.repetition = 2    

result = move_triangle_service(request_object)

print(f"Service result: {result.success}")
