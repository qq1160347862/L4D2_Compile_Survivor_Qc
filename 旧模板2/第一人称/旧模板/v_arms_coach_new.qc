// Created by Crowbar 0.74

$modelname "weapons\arms\v_arms_coach_new.mdl"

$bodygroup "arms"
{
	studio "arm.smd"
}

$KeyValues
{
    "left4neko" {
        "name" "XXX"
        "name_suffix" "coach_arms"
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

$illumposition 0 0 -31

$include "materials.qci"

$cbox 0 0 0 0 0 0

$bbox -6.782 -19.943 0 7.102 19.932 59.379

$include "qci/bone.qci"


$sequence "idle" {
	"anims\idle.smd"
	fadein 0.2
	fadeout 0.2
	fps 30
}

$include "flexbone.qci"

$proceduralbones "survivorarm.vrd"
