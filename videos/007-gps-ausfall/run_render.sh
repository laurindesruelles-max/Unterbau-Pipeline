#!/bin/sh
# Blender-Einstellungen, danach Motion-Grafiken (nacheinander, 2 Kerne)
cd /home/claude/unterbau-work
python3 /home/claude/unterbau-pipeline/engine/stadt.py v7/shots.json render7 --w 1280 --h 720 --samples 8 --extra gps --nodepth > render7.log 2>&1
MO_SCALE=0.75 python3 /home/claude/unterbau-pipeline/videos/007-gps-ausfall/plan_007.py /home/claude/unterbau-work /home/claude/unterbau-work/v7 --build-motion > motion7.log 2>&1
echo FERTIG >> render7.log
