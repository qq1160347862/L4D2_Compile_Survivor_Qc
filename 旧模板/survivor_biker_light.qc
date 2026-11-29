// Created by Crowbar 0.74

$modelname "survivors/survivor_biker_light.mdl"

$model "Biker" "head.smd" {

	$include "qci/flex.qci"
}

$include "bodygroup.qci"

$surfaceprop "flesh"

$contents "solid"

$illumposition -2.397 0.123 38.156

$eyeposition 0 0 70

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

$include "qci/survivor_biker_light_animation.qci"

//$include "qci/collision.qci"
