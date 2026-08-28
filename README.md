# Projectile Motion Simulator

A 2D projectile motion simulator built with **Python** and **Pygame**. The simulation shows projectile motion under gravity while also dabbaling with quadratic air resistance, collisions, friction, and energy loss. Although the later is kinda of simplified

## About

I created this project a few months ago when I was first getting back into coding and learning physics. At the time, I wanted to take the physics concepts I was learning in school into something tangible. Also I watched kavan amazing physics simulators and it inspired me, although am still in the very earlly stages.

 I did not upload this upon creation because I did not know the importance of documenting everything. 

## Features

* 2D projectile motion

* Gravity
* Quadratic air resistance
* Basic friction
* Wall and ground collisions
* Energy loss during collisions


## Physics
The projectile is given a launch angle than a velocity, which is then split up into x and y components, than the acceleration x is calculated using drag, y is calculated using drag and gravity, than this acceleration impacts the velocity, which than impacts its corrosponding position.
### Gravity

gravitational acceleration of:

`g = 9.81 m/s²`

is applied to the object

### Air Resistance

The simulation attempts to model quadratic drag, where the resistance increases with the square of the velocity.

The horizontal and vertical components are calculated separately.

This is a simplified model and does not account for factors such as air density, cross-sectional area, or a physically derived drag coefficient.

### Collisions

When the projectile reaches a boundary, its velocity is reversed and reduced to simulate energy loss by multiplying it with something less than zero.


## Limitations

This was an early physics programming project, so there are several limitations:

* The air-resistance model is simplified.
* Collision handling is basic and simply a reversal.
* Friction is not physically dervied.
* The numerical integration is simple.
* The simulation does not use real-world units but made up ones for simplicity.
* Learning Project, not actual physics engine.

## What I Learned

This project helped me practice:

* Python classes and object-oriented programming
* Pygame
* Debugging and iterating on a simulation

Most importantly, this project taught me how to implement the physics I learned at school, with a little outside physics, and implement it into something cool.

## Future Improvements

If I were to revisit this project, I would consider:

* More physically accurate drag
* Better Numerical integration
* A real friction system
* Separating simulation units from screen coordinates
* Adding a graphical interface for changing launch parameters in the acctual screen for better UI

## Project Status

**Completed Months Before Uploading — Early Experiment**
.This is just me uploading my early work right now, to show progression.
