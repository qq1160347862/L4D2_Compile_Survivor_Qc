// Created by Crowbar 0.74

$modelname "weapons\arms\v_arms_bill.mdl"

$bodygroup "arms"
{
	studio "arm.smd"
}

$KeyValues
{
    "left4neko" {
        "name" "XXX"
        "name_suffix" "bill_arms"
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

$bbox -6.709 -19.76 0 15.463 19.753 59.379

$include "qci/bone.qci"

$sequence "idle" {
	"anims\idle.smd"
	fadein 0.2
	fadeout 0.2
	fps 30
}

$include "flexbone.qci"

$proceduralbones "survivorarm.vrd"