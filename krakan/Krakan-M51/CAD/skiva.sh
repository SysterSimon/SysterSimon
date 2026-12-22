#!/bin/bash
set -e
export LD_LIBRARY_PATH=/workspace/scratch/m46/cura5/usr/lib/x86_64-linux-gnu
export CURA_ENGINE_SEARCH_PATH="/workspace/scratch/m46/cura5/usr/share/cura/resources/definitions:/workspace/scratch/m46/cura5/usr/share/cura/resources/extruders"
export OMP_NUM_THREADS=2
for f in "$@";do
 name=$(basename "$f" .stl)
 "/workspace/scratch/m46/cura5/usr/bin/CuraEngine" slice -j "/workspace/scratch/m46/cura5/usr/share/cura/resources/definitions/fdmprinter.def.json" -s machine_width=220 -s machine_depth=220 -s machine_height=220 -s machine_center_is_zero=false -s machine_nozzle_size=0.4 -s layer_height_0=0.16 -s layer_height=0.16 -s line_width=0.4 -s initial_layer_line_width_factor=100 -s adhesion_type=none -s support_enable=false -s center_object=true -s mesh_position_x=0 -s mesh_position_y=0 -s material_diameter=1.75 -s top_layers=5 -s bottom_layers=5 -s wall_line_count=3 -s infill_sparse_density=100 -s infill_line_distance=0.4 -s infill_pattern=lines -s infill_overlap=0 -s skin_overlap=0 -s retraction_enable=false -s min_polygon_circumference=0.5 -s speed_print=20 -e0 -s machine_nozzle_size=0.4 -s material_diameter=1.75 -s wall_line_count=3 -s retraction_enable=false -l "$f" -o "$S/$name.gcode" > "$S/$name.log" 2>&1
done
