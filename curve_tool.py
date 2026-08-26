from maya import cmds as cmds

# build a list of control curves from the current selection
control_curves = []

for obj in cmds.ls(selection=True) or []:

    # the object has to be a curve to be put into the list of control curves
    if cmds.nodeType(obj) == 'nurbsCurve':
        parent = cmds.listRelatives(obj, parent=True)
        control_curves.append(parent[0] if parent else obj)
        continue

    shapes = cmds.listRelatives(obj, shapes=True, type='nurbsCurve') or []
    if shapes:
        control_curves.append(obj)

# run the loop on each curve inside of that list
for curve in control_curves:

    # try to find an attribute called "growth"
    if cmds.attributeQuery('growth', node=curve, exists=True):
        cmds.setAttr(curve + '.growth', 10)
    else:
        # no growth attribute; pass that object and continue to the next
        pass
        continue
