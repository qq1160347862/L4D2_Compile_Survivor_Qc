// Created by Crowbar 0.74

$modelname "survivors/survivor_Biker.mdl"
$FileBufferSize 32

$NekoModel "faceeffect" {
 
	studio "dmx/face_l4n.dmx"
    
	eyeball righteye "ValveBiped.Bip01_Head1" -1.45 -2.4 61.54 "face" 1.00 4 "iris_unused" 1.4
    eyeball lefteye  "ValveBiped.Bip01_Head1" 1.45 -2.4 61.54 "face" 1.00 -4 "iris_unused" 1.4
    eyelid upper "frame01" -0.5 "frame02" 0.09 "frame03" 0.11 "righteye" "lefteye"
	eyelid lower "frame01" -0.5 "frame02" -0.09 "frame04" -0.11 "righteye" "lefteye"
    mouth 0 "mouth" "ValveBiped.Bip01_Head1" 0 1 0

    studio "dmx/face_star.dmx"
	studio "dmx/face_happy.dmx"
	studio "dmx/face_shy.dmx"
    studio "dmx/face_angry.dmx"

	$include "qci/flex_rules.qci"
}

$include "bodygroup.qci"

$KeyValues
{
    "left4neko" {
        "name" "XXX"
        "name_suffix" "francis"
        // "player_foot" {
        //     "body_group" "shoe"
        //     "0" "1.5,-1.0"
        //     "1" "-0.7,-23.0"
        // }
        "scale" "1"
    }
}

$surfaceprop "flesh"
$contents "solid"
$illumposition 0 -0.861 33.401
$eyeposition 0 0 60
$maxeyedeflection 30
$forcephonemecrossfade
$ambientboost
$mostlyopaque

$include "materials.qci"

$include "qci/attachment.qci"

$include "qci/box.qci"

$include "qci/bone.qci"

$Include "DefineBones.qci"

$include "flexbone.qci"

$proceduralbones "survivor.vrd"

$include "qci/animation.qci"

// $Include "animation/Anims_RigToZoey_ReplaceFrancis.qci"
$Include "animation/Anims_RigToZoey_ReplaceFrancis_fixed.qci"

//$include "qci/collision.qci"
