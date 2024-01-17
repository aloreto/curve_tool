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


 
 # testing commands   
getKnots_data('testShape')     
getCurve_data('testShape')
