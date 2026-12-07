import bpy
from enum import Enum
from mathutils import Vector

srcArmName = 'Armature'

GENERATEDSCRIPTSTART = f"""
import bpy
from mathutils import Vector

srcArmName = '{srcArmName}'

boneTailPositions = {{
"""

GENERATEDSCRIPTEND = """
}

def SetBoneTailPositions(srcArmName):
    srcArm = bpy.data.objects[srcArmName]
    bpy.context.view_layer.objects.active = srcArm
    bpy.ops.object.mode_set(mode='EDIT')
    
    for bone in srcArm.data.edit_bones:
        if bone.name in boneTailPositions:
            bone.tail = boneTailPositions[bone.name]

SetBoneTailPositions(srcArmName)
"""

boneOldPositionsString = ""
boneNewPositionsString = ""

class TailType(Enum):
    FIRSTCHILD = 1 # ignore childName, set this bone's tail to the first child's head
    NAMEDCHILD = 2 # set this bone's tail to the named child's head
    ALLTONAMEDCHILD = 3 # set this bone's tail, and all other children's tails that aren't the named child, to the named child's head. overwrites settings of any children
    NAMEDSIBLING = 4 # set this bone's tail to the named sibling's head. no workie if at the root but think this doesn't really matter at this scope
    TOPOSITION = 5 # ignore childName, set this bone's tail to the position in the TailInfo instead

class TailInfo:
    def __init__(self, tailType=TailType.FIRSTCHILD, boneName="", position=Vector((0.0, 0.0, 0.0))):
        self.tailType = tailType
        self.boneName = boneName
        self.position = position
        
boneTailPositions = {"chest": TailInfo(TailType.NAMEDCHILD, "neck"),
    "stomach": TailInfo(TailType.FIRSTCHILD),
    "spine": TailInfo(TailType.FIRSTCHILD),
    "chest": TailInfo(TailType.NAMEDCHILD, "neck"),
    "neck": TailInfo(TailType.FIRSTCHILD),
    "head" : TailInfo(TailType.TOPOSITION, position=Vector((0, 0.003073, 1.94265))),
    
    "clavicleL" : TailInfo(TailType.FIRSTCHILD),
    "upper_armL" : TailInfo(TailType.ALLTONAMEDCHILD, "lower_armL"),
    "lower_armL" : TailInfo(TailType.ALLTONAMEDCHILD, "handL"),
    "handL" : TailInfo(TailType.TOPOSITION, position=Vector((0.490222, 0.165189, 1.06546))),
    "thumb_L": TailInfo(TailType.FIRSTCHILD),
    "thumb_L_1": TailInfo(TailType.FIRSTCHILD),
    "thumb_L_2": TailInfo(TailType.TOPOSITION, position=Vector((0.409268, 0.000325, 0.940004))),
    "point_L1": TailInfo(TailType.FIRSTCHILD),
    "point_L2": TailInfo(TailType.FIRSTCHILD),
    "point_L3": TailInfo(TailType.TOPOSITION, position=Vector((0.522802, 0.06852, 0.87629))),
    "mid_L": TailInfo(TailType.FIRSTCHILD),
    "mid_L1": TailInfo(TailType.FIRSTCHILD),
    "mid_L2": TailInfo(TailType.TOPOSITION, position=Vector((0.494715, 0.126018, 0.875531))),
    "fingerL3": TailInfo(TailType.FIRSTCHILD),
    "fingerL3_1": TailInfo(TailType.FIRSTCHILD),
    "fingerL3_2": TailInfo(TailType.FIRSTCHILD),
    "fingerL3_end": TailInfo(TailType.TOPOSITION, position=Vector((0.499088, 0.192261, 0.89384))),
    "fingerL4": TailInfo(TailType.FIRSTCHILD),
    "fingerL4_1": TailInfo(TailType.FIRSTCHILD),
    "fingerL4_2": TailInfo(TailType.FIRSTCHILD),
    "fingerL4_end": TailInfo(TailType.TOPOSITION, position=Vector((0.49507, 0.25232, 0.928514))),
    
    "clavicleR" : TailInfo(TailType.FIRSTCHILD),
    "upper_armR" : TailInfo(TailType.ALLTONAMEDCHILD, "lower_armR"),
    "lower_armR" : TailInfo(TailType.ALLTONAMEDCHILD, "handR"),
    "handR" : TailInfo(TailType.TOPOSITION, position=Vector((-0.490222, 0.165189, 1.06546))),
    "thumbR": TailInfo(TailType.FIRSTCHILD),
    "thumbR_1": TailInfo(TailType.FIRSTCHILD),
    "thumbR_end": TailInfo(TailType.TOPOSITION, position=Vector((-0.409268, 0.000325, 0.940004))),
    "fingerR1": TailInfo(TailType.FIRSTCHILD),
    "fingerR1_1": TailInfo(TailType.FIRSTCHILD),
    "fingerR1_end": TailInfo(TailType.TOPOSITION, position=Vector((-0.522802, 0.06852, 0.87629))),
    "fingerR2": TailInfo(TailType.FIRSTCHILD),
    "fingerR2_1": TailInfo(TailType.FIRSTCHILD),
    "fingerR2_end": TailInfo(TailType.TOPOSITION, position=Vector((-0.494715, 0.126018, 0.875531))),
    "fingerR3": TailInfo(TailType.FIRSTCHILD),
    "fingerR3_1": TailInfo(TailType.FIRSTCHILD),
    "fingerR3_2": TailInfo(TailType.FIRSTCHILD),
    "fingerR3_end": TailInfo(TailType.TOPOSITION, position=Vector((-0.499088, 0.192261, 0.89384))),
    "fingerR4": TailInfo(TailType.FIRSTCHILD),
    "fingerR4_1": TailInfo(TailType.FIRSTCHILD),
    "fingerR4_2": TailInfo(TailType.FIRSTCHILD),
    "fingerR4_end": TailInfo(TailType.TOPOSITION, position=Vector((-0.49507, 0.25232, 0.928514))),
    
    "thighL" : TailInfo(TailType.ALLTONAMEDCHILD, "calfL"),
    "calfL" : TailInfo(TailType.ALLTONAMEDCHILD, "footL"),
    "footL" : TailInfo(TailType.FIRSTCHILD),
    "toeL" : TailInfo(TailType.TOPOSITION, position=Vector((0.261753, -0.138072, 0.071211))),
    
    "thighR" : TailInfo(TailType.ALLTONAMEDCHILD, "calfR"),
    "calfR" : TailInfo(TailType.ALLTONAMEDCHILD, "footR"),
    "footR" : TailInfo(TailType.FIRSTCHILD),
    "toeR" : TailInfo(TailType.TOPOSITION, position=Vector((-0.257043, -0.138072, 0.071211))),
    
    "shotgun_prop" : TailInfo(TailType.FIRSTCHILD),
    "shotgun_prop1" : TailInfo(TailType.TOPOSITION, position=Vector((0.538953, -0.213577, 0.049665))),
    "shotgun_prop_end" : TailInfo(TailType.TOPOSITION, position=Vector((0.538953, -0.50903, -0.141149))),
    
    "shield_M_00_jnt" : TailInfo(TailType.TOPOSITION, position=Vector((-0.517523, -0.346363, 1.37849))),
    "shield_M_01_jnt" : TailInfo(TailType.FIRSTCHILD),
}
        
def ResolveTailPosition(bone):
    global boneOldPositionsString
    global boneNewPositionsString
    if bone.name in boneTailPositions:
        tailInfo = boneTailPositions[bone.name]
        if isinstance(tailInfo, TailInfo):
            boneOldPositionsString += f"    \"{bone.name}\":Vector(({bone.tail[0]},{bone.tail[1]},{bone.tail[2]})),\n"
            
            match tailInfo.tailType:
                
                case TailType.FIRSTCHILD:                    
                    if bone.children is not None:
                        tailChild = bone.children[0]
                        if tailChild is not None:
                            bone.tail = tailChild.head
                            
                case TailType.NAMEDCHILD:
                    if bone.children is not None:
                        tailChild = None
                        for c in bone.children:
                            if c.name == tailInfo.boneName:
                                tailChild = c
                                break
                        if tailChild is not None:
                            bone.tail = tailChild.head
                        
                case TailType.ALLTONAMEDCHILD:
                    if bone.children is not None:
                        tailChild = None
                        for c in bone.children:
                            if c.name == tailInfo.boneName:
                                tailChild = c
                                break
                        if tailChild is not None:   
                            bone.tail = tailChild.head                         
                            for c in bone.children:
                                if c.name != tailInfo.boneName:
                                    boneTailPositions[c.name] = TailInfo(TailType.NAMEDSIBLING, tailInfo.boneName)
                            
                case TailType.NAMEDSIBLING:
                    if bone.parent is not None:
                        tailSibling = None
                        for c in bone.parent.children:
                            if c.name == tailInfo.boneName:
                                tailSibling = c
                                break
                        if tailSibling is not None:
                            bone.tail = tailSibling.head
                            
                case TailType.TOPOSITION:
                    bone.tail = tailInfo.position

            boneNewPositionsString += f"    \"{bone.name}\":Vector(({bone.tail[0]},{bone.tail[1]},{bone.tail[2]})),\n"
        else:
            print(f"{bone.name} does not direct to a TailInfo instance! {type(boneTailPositions[bone.name])}")
        
def ApplyVisualFixes(srcArmName):
    srcArm = bpy.data.objects[srcArmName]
    bpy.context.view_layer.objects.active = srcArm
    bpy.ops.object.mode_set(mode='EDIT')
    for bone in srcArm.data.edit_bones:
        ResolveTailPosition(bone)  
    print(f"REVERT POSITIONS SCRIPT:\n{'#'*30}{GENERATEDSCRIPTSTART + boneOldPositionsString + GENERATEDSCRIPTEND}{'#'*30}{'\n'*10}")
    print(f"APPLY POSITIONS SCRIPT:\n{'#'*30}{GENERATEDSCRIPTSTART + boneNewPositionsString + GENERATEDSCRIPTEND}{'#'*30}")

ApplyVisualFixes(srcArmName)