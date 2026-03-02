# 2D CAM Software

Draw-to-GCode conversion for educational CNC machining.

## The Problem

Students need to go from digital design to physical parts on a CNC machine, but traditional CAM workflows have a steep learning curve and manual GCode setup is error-prone. Educational environments need a simpler path from drawing to cutting.

## The Solution

A 2D CAM application that converts vector drawings into machine-ready GCode and handles workpiece zero automatically. Users draw on a computer and run the same design on a CNC with minimal setup. Automated toolpath generation and Z-axis homing reduce setup errors and the technical knowledge required to operate the machine.

## Technical Implementation

### Draw-to-GCode Conversion

The draw2gcode pipeline takes 2D vector geometry and produces optimized GCode toolpaths. It infers cutting order, generates moves, and sets feed rates and spindle commands.

- **Path optimization** — Efficient cutting order to reduce machining time
- **Tool selection** — Tool libraries used to pick tools from geometry
- **Feed rate calculation** — Feed rates from material and tool data
- **Multi-pass support** — Multiple depth passes for deeper cuts

### Auto Z-Axis Homing

The Z-homing routine probes the material surface to set workpiece zero. This removes manual zeroing mistakes and keeps depth consistent across parts.

## Results

Students can go from concept to finished part in minutes. Automated GCode and Z-homing remove common setup errors and lower the bar to using CNC in the lab, making manufacturing more accessible in education.
