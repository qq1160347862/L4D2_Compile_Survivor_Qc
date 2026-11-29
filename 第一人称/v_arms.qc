// by Starfelll

// $Include "QCIs/Shared.qci"
$DefineVariable custom_model "smd/主手臂.smd"
$DefineVariable custom_model_name "模型名称"

// nekomdl.exe -Darms_name zoey v_arms.qc
$ModelName weapons\arms\v_arms_bill.mdl

$BodyGroup "arms" {
    studio $custom_model$
    //blank
}

$bodygroup "其它附件"
{
	studio "smd/其它附件.smd"
    blank
}

$Sequence "idle" $custom_model$ Pick "BindPose" frame 0 0

$SurfaceProp "default"
$Contents "solid"
$IllumPosition 0 0 -31

$include "materials.qci"

$CBox 0 0 0 0 0 0
$bbox -6.886 -20.236 0 7.102 20.209 59.379
$MostlyOpaque //$Opaque // 
$AmbientBoost
$include "qci/bone.qci"
$include "flexbone.qci"
$proceduralbones "survivorarm.vrd"


$IF arms_name == "bill"
    $DefineVariable name_suffix "Bill_arms"
$ELIF arms_name == "coach_new"
    $DefineVariable name_suffix "Coach_arms"
$ELIF arms_name == "mechanic_new"
    $DefineVariable name_suffix "Ellis_arms"
$ELIF arms_name == "francis"
    $DefineVariable name_suffix "Francis_arms"
$ELIF arms_name == "louis"
    $DefineVariable name_suffix "Louis_arms"
$ELIF arms_name == "gambler_new"
    $DefineVariable name_suffix "Nick_arms"
$ELIF arms_name == "producer_new"
    $DefineVariable name_suffix "Rochelle_arms"
$ELIF arms_name == "zoey"
    $DefineVariable name_suffix "Zoey_arms"
$Else
    $DefineVariable name_suffix ""
$EndIF

$KeyValues {
$IFDef custom_model_name
    "purple_mood" {
        "name" $custom_model_name$
        "name_suffix" $name_suffix$
    }
$EndIF
    usqc "3.6"
}

$IFDef l4n_survivor
    $ModelName l4n\s\$l4n_survivor_dir$\v_arms_$arms_name$.mdl
$Else
    $IFDef arms_name
        $ModelName weapons\arms\v_arms_$arms_name$.mdl
    $EndIF
$EndIF

// $IFDef release
//     $IFDef main_mdl
//         $ModelName l4n/s/$l4n_survivor_dir$/1.mdl
//     $EndIF
//     $InternalName l4n/s/$l4n_survivor_dir$/1.mdl
// $EndIF

//r_flushlod