import math

class Forme:
    def __init__(self, longueur):
        self.longueur = longueur

    def aire(self):
        pass

    def perimetre(self):
        pass

class cercle(Forme):
  def aire(self):
    return math.pi * self.longueur
  def perimetre(self):
    return 2 * math.pi * self.longueur

class triangle(Forme):
  def aire(self):
    return (math.sqrt(3) / 4) * self.longueur**2
  def perimetre(self):
    return 3 * self.longueur
    
class rectangle(Forme):
  def aire(self):
    return self.longueur**2
  def perimetre(self):
    return self.longueur * 4

class pentagone(Forme):
  def aire(self):
    return (5 * self.longueur**2) / (4 * tan(π/5))
  def perimetre(self):
    return 5 * self.longueur

class hexagone(Forme):
  def aire(self):
    return  3*√3 / 2 * (self.longueur**2)
  def perimetre(self):
    return 6 * self.longueur

class heptagone(Forme):
  def aire(self):
    return  (7 * self.longueur**2) / (4 * tan(π/7))
  def perimetre(self):
    return 7 * self.longueur

class octagone(Forme):
  def aire(self):
    return  2 * (1 + √2) * self.longueur**2
  def perimetre(self):
    return 8 * self.longueur
