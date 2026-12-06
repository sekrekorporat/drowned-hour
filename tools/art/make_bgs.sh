#!/bin/bash
cd /work/vn; S=tools/art/bg_paint.sh; A=art_src/dl
$S $A/canal/0.jpg canal_night night & $S $A/pier/1.jpg harbour_night night & $S $A/pier/0.jpg pier_blue dusk & wait
$S $A/ferry/0.jpg pier_nine dusk & $S $A/gantry/1.jpg gantry dusk & wait
$S $A/office/1.jpg office office & $S $A/street/0.jpg street_rain night & wait
$S $A/steps/0.jpg barge_morning morning & $S $A/steps/2.jpg quay_day morning & wait
$S $A/canal/1.jpg high_water etch
cd game/images/bg && montage -label '%f' $(ls *.jpg | grep -v wide) -tile 4x -geometry 400x225+3+3 -pointsize 12 /work/vn/art_src/bg_sheet.jpg && echo sheet
