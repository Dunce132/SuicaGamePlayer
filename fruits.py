import pygame

class SuicaFruit:
    """
    Things to implement:
    - fruits + size
    - bounce physics
    - fruit gravity, merge, and fruits touchihng
    - early representation is just a colored circle for simplicity
    - sub class for each fruit b/c radius + color are different but hard-coded
        - drop speed and gravity are inhereted
    """
    def __init__(self):
        self.drop_speed = 5
        self.gravity = 5
        self.start_bounce = 5
        self.center = set(0, 0)
        pass


    """
    Check at a frame if a fruit's radius overlaps or is touching
    """
    def is_touching(self, fruit2):
        pass
    

    class fruit1:
        def __init__(self):
            self.radius = 5
            self.color = red

    class fruit2:
        def __init__(self):
            self.radius = 7.5
            self.color = red
    
    class fruit3:
        def __init__(self):
            self.radius = 11.25
            self.color = purple
    
    class fruit4:
        def __init__(self):
            self.radius = 16.875            
            self.color = light_orange
    
    class fruit5:
        def __init__(self):
            self.radius = 25
            self.color = orange
    
    class fruit6:
        def __init__(self):
            self.radius = 38
            self.color = red
    
    class fruit7:
        def __init__(self):
            self.radius = 57
            self.color = yellow
    
    class fruit8:
        def __init__(self):
            self.radius = 85
            self.color = pink

    class fruit9:
        def __init__(self):
            self.radius = 128
            self.color = yellow
    
    class fruit10:
        def __init__(self):
            self.radius = 192
            self.color = light_green
    
    class fruit11:
        def __init__(self):
            self.radius = 288
            self.color = green