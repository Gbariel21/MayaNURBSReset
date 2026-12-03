import maya.cmds as cmds


WINDOW_NAME = "nurbsControlResetWindow"


def reset_selected_controls():
    
    controls = cmds.ls(selection=True, long=True)

    if not controls:
        print("You don't have any controls selected!")
        return

    failed_attributes = []
    reset_count = 0
    control_count = 0

    #Default values for all the transforms
    attributes = {
        "translateX": 0,
        "translateY": 0,
        "translateZ": 0,
        "rotateX": 0,
        "rotateY": 0,
        "rotateZ": 0,
        "scaleX": 1,
        "scaleY": 1,
        "scaleZ": 1
    }

    for control in controls:

        #Checks if the object selected is/has a NURBS control
        shapes = cmds.listRelatives(
            control,
            shapes=True,
            noIntermediate=True,
            fullPath=True
        )

        if not shapes:
            continue

        is_nurbs = False

        for shape in shapes:
            if cmds.objectType(shape) == "nurbsCurve":
                is_nurbs = True
                break

        if not is_nurbs:
            continue

        control_count += 1

        #Resets every attribute that can be changed
        for attribute, default_value in attributes.items():

            full_attribute = control + "." + attribute

            try:
                current_value = cmds.getAttr(full_attribute)

                #If the value was already at (0,0), leave it alone
                if current_value == default_value:
                    continue

                cmds.setAttr(full_attribute, default_value)
                reset_count += 1

            except RuntimeError:
                failed_attributes.append(full_attribute)

    print("")
    print("All NURBS Controls have been moved back to their original spots")
    print("----------------------------")

    if failed_attributes:
        print("")
        print("There are controls that couldn't be reset:")

        for attribute in failed_attributes:
            print(" - " + attribute)

    else:
        print("")
        print("All available controls were reset.")

    print("")


def create_nurbs_reset_window():

    # If the reset window is already opened, prevent a new one from opening
    if cmds.window(WINDOW_NAME, exists=True):
        cmds.deleteUI(WINDOW_NAME)

    cmds.window(
        WINDOW_NAME,
        title="NURBS Control Reset",
        widthHeight=(300, 150),
        sizeable=False
    )

    cmds.columnLayout(
        adjustableColumn=True,
        rowSpacing=10
    )

    cmds.text(
        label="Select the controls you want to reset.",
        height=45
    )

    cmds.button(
        label="RESET CONTROLS?",
        height=80,
        command=lambda x: reset_selected_controls ()
    )

    cmds.showWindow(WINDOW_NAME)


create_nurbs_reset_window()