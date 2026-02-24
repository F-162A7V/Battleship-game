class SOL:
    def __init__(self,bx,by,bd,bs):
        self.hp = 100
        self.x = bx
        self.y = by
        self.d = bd
        self.s = bs


    def __repr__(self):
        return f'Ship of the line at ({self.x},{self.y}) heading {str(self.d).zfill(3)} degrees at {self.s} knots'

    def __str__(self):
        return f'Ship of the line at ({self.x},{self.y}) heading {str(self.d).zfill(3)} degrees at {self.s} knots'


