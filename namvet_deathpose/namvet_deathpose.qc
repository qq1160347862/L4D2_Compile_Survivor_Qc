// Created by Crowbar 0.74

$modelname "survivors/NamVet/namvet_deathpose.mdl"

$staticprop

$DefineVariable custom_model_name "XXX"

$BodyGroup "⭐hairAcc"
{
	studio "smd/hairAcc1.smd"
	studio "smd/hairAcc2.smd"
	studio "smd/hairAcc3.smd"
	blank
}

$BodyGroup "face"
{
	studio "smd/face_death.smd"
}

//$include "namvet_deathpose_lod.qci"

$KeyValues
{
$IFDef custom_model_name
    "purple_mood" {
        "name" $custom_model_name$
        "name_suffix" "bill_deathpose"
        // "player_foot" {
        //     "body_group" "shoe"
        //     "0" "1.5,-1.0"
        //     "1" "-0.2,-23.0"
        // }
        "scale" "1"
    }
$EndIF
    usqc "3.7"
}

$mostlyopaque

$surfaceprop "default"

$contents "solid"

$illumposition 0.273 -24.745 13.737

$cdmaterials "yulily\XXX"

$include "namvet_deathpose_box.qci"

$include "namvet_deathpose_bone.qci"

$include "namvet_deathpose_animation.qci"
