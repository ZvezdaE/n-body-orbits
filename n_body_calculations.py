#------------------------------------------------------------------
# Classes for creating n-body orbit data.
# ----------------------------------------------------------------- 

from dataclasses import dataclass
import numpy as np

@dataclass
class Point():
    """Creates a point object in 3 dimensional space with an x, y and z component.
    The point object can be used with all the standard mathematical functions.

    Attributes:
        x (int): x coordinate of the point
        y (int): y coordinate of the point
        z (int): z coordinate of the point
    """

    x: float = 0
    y: float = 0
    z: float = 0

    def __repr__(self):
        return f"x: {self.x}, y: {self.y}, z: {self.z}"
    
    def __add__(self, other):
        try:
            return Point(self.x + other.x, self.y + other.y, self.z + other.z)
        except TypeError:
            print(f"Incorrect type used. Expected Point received {type(other).__name__}")

    def __sub__(self,other):
        try:
            return Point(self.x - other.x, self.y - other.y, self.z - other.z)
        except TypeError:
                    print(f"Incorrect type used. Expected Point, received {type(other).__name__}")
    
    def __mul__(self, other):

        if not isinstance(other, (int, float)) or isinstance(other, bool):
             raise TypeError(f"Incorrect Type used. Expected int of float, receievd {type(other).__name__}")
        else:
            return Point(self.x * other, self.y * other, self.z * other)
    
    def __pow__(self, power):
        if not isinstance(power, (int, float)) or isinstance(power, bool):
            raise TypeError(f"Incorrect Type used. Expected int of float, receievd {type(power).__name__}")
        else:
            return Point(self.x**power, self.y**power, self.z**power)
    
    def __hash__(self) -> int:
        return hash((self.x, self.y, self.z))
    
    def __eq__(self, comp_point: object) -> bool:

        if not isinstance(comp_point, "Point"):
            return NotImplemented
        return (self.x, self.y, self.z) == (comp_point.x, comp_point.y, comp_point.z)
    
    def distance(self, comp_point: "Point") -> float|None:
        """Returns the diestance between the point and a second point in 3 Dimensional space."""
        try:
            return np.sqrt((self.x - comp_point.x)**2 + (self.y - comp_point.y)**2 + (self.z - comp_point.z)**2)

        except TypeError:
            print(f"Incorrect type used. Expected Point, received {type(comp_point).__name__}")


@dataclass
class Body():
    """Create a body object.
    
    The object manages all attributes of the body as well as the history of it's location, velocity
    and acceleration.
    
    Attributes:
        mass (float): the mass of the body.
        location (Point): the starting location of the body.
        location_history (list): the location history of the body.
        velocity (Point): the velocity point which creates the velocity vector of the body.
        velocity_history (list): the list of velocity points.
        acceleration (Point): The acceleration point which creates the acceleration vector of the body.
        acceleration_history (list): the list of acceleration points.
        name (str): The identifying name of the object."""
    
    def __init__(self, mass:float, location:Point, velocity:Point, name:str = ""):
        """Initialises the body with mass, location, velocity and name."""
        self.mass = mass
        self.location = location
        self.location_history = [location]
        self.velocity = velocity
        self.velocity_history = [velocity]
        self.acceleration = Point(0,0,0)
        self.acceleration_history = [self.acceleration]
        self.name = name

    def __repr__(self):

        return f"Body: {self.name}\nMass: {self.mass}\nLocation: {self.location}\nVelocity: {self.velocity}\nAcceleration: {self.acceleration}"

    def distance(self, other_body: "Body") -> float|None:
        """calculate the distance between the current location of two bodies.
        
        Args: other_body (Body): The body that the distance between is to be calculated
        
        Returns:
            float: The distance between the two bodies.
        """

        try:
            return self.location.distance(other_body.location)
        except TypeError:
            print(f"Incorrect type used. Expected Body, received {type(other_body).__name__}")

    def update(self) -> None:
        """Update the location, velocity and acceleration history based on the current values"""
        self.location_history.append(self.location)
        self.velocity_history.append(self.velocity)
        self.acceleration_history.append(self.acceleration)

class three_body_calc:

    def __init__(self, gravity:float = 6.67408e-11, steps:int = 1, time_step:float = 0.001, num_bodies:int = 3, debug:bool = False):
        
        self.gravity = gravity
        self.steps = steps
        self.timestep = time_step
        self.num_bodies = num_bodies
        self.bodies = []
        self.adding_body = False
        self.debug = debug
 
    def _single_body_calc(self, body_index:int) -> None:
        #acceleration = Point(0,0,0)
        target_body = self.bodies[body_index]
        for index, external_body in enumerate(self.bodies):
            if index != body_index:
                #r = (target_body.location.x - external_body.location.x)**2 + (target_body.location.y - external_body.location.y)**2 + (target_body.location.z - external_body.location.z)**2
                r = self.bodies[body_index].distance(external_body)
                #r = (self.bodies[body_index].location - external_body.location)**2
                #r = np.sqrt(r)
                tmp = self.gravity * external_body.mass / r**3
                self.bodies[body_index].acceleration += (external_body.location - self.bodies[body_index].location) * tmp
                #self.bodies[body_index].acceleration.x += tmp * (external_body.location.x - target_body.location.x)
                #self.bodies[body_index].acceleration.y += tmp * (external_body.location.y - target_body.location.y)
                #self.bodies[body_index].acceleration.z += tmp * (external_body.location.z - target_body.location.z)

        #return acceleration
    
    def _compute_acceleration(self) -> None:

        if self.debug:
            print("Running compute_acceleration")
        for body_index, _ in enumerate(self.bodies):
            for index, external_body in enumerate(self.bodies):

                if index != body_index:
                    if self.debug:
                        print(f"Body Index acceleration: {self.bodies[body_index].acceleration}")
                        print(f"external body acceleration: {self.bodies[index].acceleration}")
                    r = self.bodies[body_index].distance(external_body) #  np.sqrt((self.bodies[body_index].location - external_body.location)**2)
                    mass_effect = self.gravity * external_body.mass / r**3
                    self.bodies[body_index].acceleration += (external_body.location - self.bodies[body_index].location) * mass_effect
    
    def _compute_velocity(self) -> None:
        
        for body_index, _ in enumerate(self.bodies):
            self.bodies[body_index].velocity += self.bodies[body_index].acceleration * self.timestep
            #self.bodies[body_index].velocity.y += self.bodies[body_index].acceleration.x * self.timestep
            #self.bodies[body_index].velocity.y += self.bodies[body_index].acceleration.x * self.timestep
            #self.bodies[body_index].velocity.y += self.bodies[body_index].acceleration.x * self.timestep

    def _compute_location(self) -> None:

        for body_index, _ in enumerate(self.bodies):
            self.bodies[body_index].location += self.bodies[body_index].velocity

    def _update_bodies(self) -> None:

        for body_index, _ in enumerate(self.bodies):
            self.bodies[body_index].update()

    def single_step(self) -> None:

        self._compute_acceleration()
        self._compute_velocity()
        self._compute_location()
        
    
    def generate_bodies(self):
        """Randomly generates each body for the n bodys that have been specified
        in the initialisation. 
        """
        if self.adding_body:
            num_of_bodies = 1
        else:
            num_of_bodies = self.num_bodies
        for i in range(num_of_bodies):
            # TODO: Add random generation of body starting values
            i = 0

    def add_bodies(self, body_detail:Body|None = None, num_to_add: int = 0) -> None:
        
        if isinstance(body_detail, Body):
            self.bodies.append(body_detail)
            self.num_bodies += 1
        elif body_detail is None:
            self.adding_body = True
            for _ in range(num_to_add):
                self.bodies.append(self.generate_bodies())
            self.adding_body = False
        else:
            raise TypeError(f"Expected body but recived {type(body_detail).__name__}")
        
    def get_bodies(self, body_index = None, print_bodies: bool = False) -> Body|list[Body]|None:

        if isinstance(body_index, int):
            if print_bodies:
                print(self.bodies[body_index])
            else:
                return self.bodies[body_index]
        else:
            if print_bodies:
                for body in self.bodies:
                    print(body)
                    print("")
            else:
                return self.bodies