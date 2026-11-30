#!/bin/sh
# Blender-Einstellungen, danach Motion-Grafiken (nacheinander, 2 Kerne)
cd /home/claude/unterbau-work
python3 /home/claude/unterbau-pipeline/engine/stadt.py v6/shots.json render6 --w 1280 --h 720 --samples 8 --extra notruf,wasser --nodepth > render6.log 2>&1
MO_SCALE=0.75 python3 /home/claude/unterbau-pipeline/videos/006-leitungswasser/plan_006.py /home/claude/unterbau-work /home/claude/unterbau-work/v6 --build-motion > motion6.log 2>&1
echo FERTIG >> render6.log
