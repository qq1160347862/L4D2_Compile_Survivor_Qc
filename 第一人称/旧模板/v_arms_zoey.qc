// Created by Crowbar 0.74

$modelname "weapons\arms\v_arms_zoey.mdl"

$bodygroup "arms"
{
	studio "arm.smd"
}

$KeyValues
{
    "left4neko" {
        "name" "XXX"
        "name_suffix" "zoey_arms"
        // "player_foot" {
        //     "body_group" "shoe2"
        //     "0" "0.5,-2.0"
        //     "1" "-1.2,-10.0"
        // }
        "scale" "1"
    }
}

$surfaceprop "default"

$contents "solid"

$illumposition 0.01 -0.598 29.827

$include "materials.qci"

$cbox 0 0 0 0 0 0

$bbox -5.906 -20.019 0 7.102 20.04 59.654

$include "qci/bone.qci"

$sequence "idle" {
	"anims\idle.smd"
	fadein 0.2
	fadeout 0.2
	fps 30
}

$include "flexbone.qci"

$proceduralbones "survivorarm.vrd"