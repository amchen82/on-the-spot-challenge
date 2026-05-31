from pybricks.tools import hub_menu
from pybricks.hubs import PrimeHub
from pybricks.parameters import Button,Color

hub = PrimeHub()

selected = hub_menu("1","2","3","4","5","6")
hub.system.set_stop_button(Button.CENTER)

hub.light.on(Color.BLUE)

if selected == "1":
    import runfirst
elif selected == "2":
    import run1andhalf