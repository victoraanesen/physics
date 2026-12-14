from math import sqrt
from tkinter import *

X = 70
Y = 70
WIDTH = 800
HEIGHT = 800

class Globe():
    """The Globe class does all the calculations needed to simulate the light 
    on the globe and returns the intensity to be printed."""
    def __init__(self, radius, light_source: tuple[float,float], x_center, y_center):
        """Creates a globe with a radius and a light source with x- and y-coordinates. 
        Also calculates the z-coordinate for the light source."""
        self.radius = radius
        self.x_zero = light_source[0]
        self.y_zero = light_source[1]
        self.x_center = x_center
        self.y_center = y_center
        self.z_zero = sqrt((radius**2)-((light_source[0])**2)-((light_source[1])**2))

    def globe_point(self, radius, x_pos, y_pos):
        """Calculates the z-coordinate for any given x- and y-coordinates. Returns a list for the position."""
        z_squared = ((radius**2)-((x_pos-self.x_center)**2)-((y_pos-self.y_center)**2))
        if z_squared <= 0: return [0,0,0]
        else: return [x_pos, y_pos, sqrt(z_squared)]
    
    def light_intensity(self, position: list[float,float,float], state):
        """Calculates the intensity in any given position on the globe. Returns a string to be printed or the intensity as a float."""    
        intensity = max((((position[0]-self.x_center)*self.x_zero + (position[1]-self.y_center)*self.y_zero + position[2]*self.z_zero)/(self.radius**2)), 0)
        if state == 'terminal':
            if intensity == 0 or sqrt(position[0]**2+position[1]**2+position[2]**2) < self.radius/2: intensity = 'M'
            elif 0 < intensity <= 0.3: intensity = '*'
            elif 0.3 < intensity <= 0.5: intensity = '+'
            elif 0.5 < intensity <= 0.7: intensity = '-'
            elif 0.7 < intensity <= 0.9: intensity = '.'
            elif 0.9 < intensity <= 1: intensity = ' '
            elif intensity >= 1: intensity = ' '
            return intensity
        elif state == 'graphics':
            return intensity
    
    def globe_printer(self):
        """Loops through all x- and y-coordinates of the chosen intervals and calculates the 
        position and light intensity to print using globe_point() and light_intensity(). Also appends the 
        intensity to a list and converts it to a string if the user would like to print the globe in a file."""
        intensity_list = []
        for y in range(Y):
            for x in range(X):
                position = self.globe_point(self.radius, x, y)
                intensity = self.light_intensity(position, state = 'terminal')
                print(intensity, end ='')
                intensity_list.append(intensity)
            print()
            intensity_list.append('\n')
        image = ''.join(intensity_list)
        return image
    
class CLI:
    """Creates the command line interface for the user. Controls input and starts the simulation."""
    def __init__(self):
        """Retrieves all input data needed. Controls input and creates 
        Globe object. Runs simulations and graphics"""
        self.radius = input('Give a radius between 10 and 35 for the globe:')
        self.source_x = input('Give an x-value for the light source between -10 and 10:')
        self.source_y = input('Give a y-value for the light source between -10 and 10:')
        self.file = input('Insert a file to inscribe the globe, leave blank to plot the globe in the terminal:')
        self.graphics = input('Would you like to plot the globe with graphics?? (y/n):')
        if self.parse_input():
            self.source = (self.source_x, self.source_y)
            self.globe = Globe(self.radius, self.source, X/2, Y/2)
            self.main()
        else: self.__init__()

    def main(self):
        """Runs the simulation and graphics. Checks if a file is desired."""
        if self.file != '': self.file_printer(self.globe, self.file)
        if self.graphics == 'y': Graphics(self.radius, self.source)
        else: self.globe.globe_printer()
        

    def file_printer(self, globe_object, file):
        """Runs simulation and prints output in a file."""
        with open(file, 'w', encoding = 'utf-8') as f:
            f.write(globe_object.globe_printer())

    def parse_input(self):
        """Controls validity of input."""
        try:
            self.radius = int(self.radius)
            self.source_x = int(self.source_x)
            self.source_y = int(self.source_y)
            if 10 > self.radius or self.radius > 35: raise
        except:
            print('Please insert an integer within the approved interval.')
            return False
        try:
            z_zero = sqrt(self.radius**2-self.source_x**2-self.source_y**2)
        except:
            print('Your light source is incorrectly positioned. Please insert coordinates within the approved interval')
            return False
        if self.graphics == 'y' or self.graphics == 'n':
            pass
        else:
            print('Please specify if you would like the globe plotted with y/n.')
            return False
        return True
            


class Graphics():
    """Runs the graphics for the simulation."""
    def __init__(self, radius, light_source: tuple[float, float]):
        """Normalizes values for window, creates canvas and adjusted globe object."""
        self.pixel_radius = self.normalized_to_pixel(radius)
        self.source_x = self.normalized_to_pixel(light_source[0])
        self.source_y = self.normalized_to_pixel(light_source[1])
        self.source = (self.source_x, self.source_y)
        self.globe = Globe(self.pixel_radius, self.source, WIDTH/2, HEIGHT/2)
        self.window = Tk()
        self.canvas = Canvas(self.window, width = WIDTH, height = HEIGHT, bg = "#000000")
        self.img = PhotoImage(width = WIDTH, height = HEIGHT)
        self.main()

    def main(self):
        """Creates image on canvas, runs mainloop and calls plot-method."""
        self.canvas.pack()
        self.canvas.create_image((WIDTH/2, HEIGHT/2), image = self.img, state = 'normal')
        self.globe_plotter(self.img, self.globe)
        mainloop()

    def globe_plotter(self, img, globe_object):
        """Loops through x- and y-coordinates of the canvas and calculates using Globe methods. 
        Plots final color on canvas."""
        for y in range(HEIGHT):
            for x in range(WIDTH):
                position = globe_object.globe_point(self.pixel_radius, x, y)
                if sqrt(position[0]**2+position[1]**2+position[2]**2) < self.pixel_radius/2:
                    img.put("#000000", (x,y))
                else:
                    intensity = self.intensity_interpreter(self.globe, position)
                    img.put(intensity, (x, y))

    def normalized_to_pixel(self, n: int):
        """Multiplies the input values with an adjustment of the window size to fit canvas properly."""
        n = (WIDTH/80)*n 
        return n

    def intensity_interpreter(self, globe_object, position: list[float, float, float]):
        """Multiplies intensity with a color for graphics."""
        intensity = globe_object.light_intensity(position, state = 'graphics')
        color = "#00EEFF"
        color_r = min(int(intensity * int(color[3:5], 16)), 255)
        color_g = min(int(intensity * int(color[1:3], 16)), 255)
        color_b = min(int(intensity * int(color[5:7], 16)), 255)
        return f'#{color_r:02x}{color_g:02x}{color_b:02x}'
        
if __name__ == '__main__':
    CLI()
