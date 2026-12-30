class Outer:
    def __init__(self):
        print("Outer class")
    
    class Inner:
        def __init__(self):
            print("Inner class")

# Outer class object
o = Outer()

# Inner class object (different ways)
i = o.Inner()          # via outer object
i1 = Outer.Inner()     # directly via outer class
i2 = Outer().Inner()   # anonymous outer object