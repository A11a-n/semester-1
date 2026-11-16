# Week 1.5, Session 1: Task 3

class Point:
    """
    A Point in 2D space.
    """

    # Add constructor here
    def __init__(self, x, y):
        self.x = x
        self.y = y

    # Add distance() method here
    def distance(self):
        return (self.x**2 + self.y**2)**0.5

    # Add distance_to() method here
    # (This will need a parameter representing another point)
    def distance_to(self, other):
        return ((self.x - other.x)**2 + (self.y - other.y)**2)**0.5

p1 = Point(3, 4)

print("X coordinate:", p1.x)
print("Y coordinate:", p1.y)
print("Distance from origin:", p1.distance())
# Finally, add code here to demonstrate use of Point
p2 = Point(0, 0)
print("Distance between points:", p1.distance_to(p2))

p2 = Point(6, 8)

print("\nPoint 2:")
print("X coordinate:", p2.x)
print("Y coordinate:", p2.y)
print("Distance between points:", p1.distance_to(p2))