**Overview**: 
This project is the onramp task for the NOVA research group at UT Dallas, a research group focusing on making autonomous vehicles open source. It is a ROS 2 turtlesim project, where one turtle follows the movement of the user's mouse, while a second turtle either chases or runs away from the first turtle, and stopping after reaching a certain distance close to or far from the first turtle.
It is designed for a Windows host computer, to be run in docker containers that use ubuntu:jammy. 

**Architecture**: 
Two docker containers were used, both using a ubuntu:jammy image with ROS 2 Humble installed, compiled from source.

**Technologies**: 
ROS 2 Humble, Docker, Python, ubuntu:jammy

**Breakdown**: 
The controller package under the onramp_1 workspace creates the turtlesim GUI and spawns the player turtle and NPC turtle. goal.py tracks the host's mouse movement, forwards and converts it to turtlesim coordinates, and drives the player turtle to the coordinates. 
The controller2 package under the onramp_2 workspace controls the navigation mode of the NPC. Every 10 seconds, it alternates between chasing the player or running away from it. mode_change.py uses a boolean message to track the mode of the NPC. npc.py subscribes to the player turtles position, and runs towards or away from it. It stops after reaching a certain distance close to or away from the player turtle. 

**Demonstration**: 
https://utdallas.box.com/s/nuhbhqwef10sn34ei8t326nk6g5z7dbs 

**Notice**: 
This project was developed and tested using ROS 2 Humble in two separate Docker containers. The container environments were configured locally and are not currently provided as reproducible Docker builds.

The source code is available in this repository, but recreating the original runtime environment requires independently configuring ROS 2 Humble and the associated dependencies.
