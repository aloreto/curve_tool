import os
import json
from maya import cmds as cmds
from maya import OpenMaya as om # this is the maya API library
import re 


def getKnots_data(CurveShape=None):

    # creating an instance and a selection place holder
    mObj = om.MObject()
    sel = om.MSelectionList()

    # adding the curveShape to the selection place holder of the instance
    # get the dependent node to call functions
    sel.add(CurveShape)
    sel.getDependNode(0, mObj)

    # creating an instance of the NURBS class to operate with it
    # creating an instance of the double array class which is a container with double precision floating numbers
    curve_instance = om.MFnNurbsCurve(mObj)
    knots_instance = om.MDoubleArray()

    # calling the getKnots method to find the knots data and filling the MDouble array container
    # returning the result contained in the MDoubleArray container
    curve_instance.getKnots(knots_instance)
    return [knots_instance[i] for i in range(knots_instance.length())]   
    
 
def getCurve_data(CurveShape=None):

    CurveShapeDict = {
                        'points':[],
                        'knots':[],
                        'form': cmds.getAttr(curveShape + '.form'),
                        'degree': cmds.getAttr(curveShape + '.degree'),
                        'colour': cmds.getAttr(curveShape + '.overrideColor'), }

    CVs=cmds.getAttr(curve1 + '.cv[*]')

    for i in range(CVs):
        points.append(i)

    print(CurveShapeDict)


def getControlCurves_fromSelection():

    # this script is based on selection
    # only objects that are curves are put into the list of control curves
    selection = cmds.ls(selection=True, long=True) or []
    control_curves = []

    for obj in selection:

        # if a nurbsCurve shape is selected, use its parent transform as the control
        if cmds.nodeType(obj) == 'nurbsCurve':
            parents = cmds.listRelatives(obj, parent=True, fullPath=True) or []
            if not parents:
                continue
            obj = parents[0]

        # the object has to be a curve (transform with a nurbsCurve shape)
        curve_shapes = cmds.listRelatives(obj, shapes=True, type='nurbsCurve', fullPath=True) or []
        if not curve_shapes:
            continue

        if obj not in control_curves:
            control_curves.append(obj)

    return control_curves


def setGrowth_onControlCurves(value=10):

    # run the loop on each curve inside the control curves list
    control_curves = getControlCurves_fromSelection()

    for curve in control_curves:

        # try to find an attribute called "growth"
        if cmds.attributeQuery('growth', node=curve, exists=True):
            cmds.setAttr(curve + '.growth', value)
        else:
            # object has no growth attribute; pass and continue to the next
            continue


# set growth to 10 on selected control curves that have the attribute
setGrowth_onControlCurves()

# testing commands
# getKnots_data('testShape')
# getCurve_data('testShape')
