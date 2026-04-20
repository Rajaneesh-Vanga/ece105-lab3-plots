"""Generate publication-quality sensor data visualizations.

This script creates synthetic temperature sensor data using NumPy
and produces scatter, histogram, and box plot visualizations saved
as PNG files.

Usage
-----
    python generate_plots.py
"""

def generate_data(seed):
    """Generate simulated temperature readings from two sensors.

    Creates 200 synthetic temperature readings for two sensors using a seeded
    random number generator. Sensor A has a mean of 25°C with standard deviation
    of 3°C, while Sensor B has a mean of 27°C with standard deviation of 4.5°C.
    Timestamps are uniformly distributed from 0 to 10 seconds and sorted.

    Parameters
    ----------
    seed : int
        Seed for the NumPy random number generator to ensure reproducibility.

    Returns
    -------
    sensor_a : ndarray
        Temperature readings from Sensor A, shape (200,), in degrees Celsius.
    sensor_b : ndarray
        Temperature readings from Sensor B, shape (200,), in degrees Celsius.
    timestamps : ndarray
        Sorted timestamps corresponding to sensor readings, shape (200,),
        uniformly distributed from 0 to 10 seconds.
    """
    import numpy as np
    
    rng = np.random.default_rng(seed)
    
    n_readings = 200
    timestamps = np.sort(rng.uniform(0.0, 10.0, size=n_readings))
    sensor_a = rng.normal(loc=25.0, scale=3.0, size=n_readings)
    sensor_b = rng.normal(loc=27.0, scale=4.5, size=n_readings)
    
    return sensor_a, sensor_b, timestamps


# Create a function plot_scatter(ax, timestamps, sensor_a, sensor_b) that takes
# an existing Axes object and plots sensor readings vs time on it. Color Sensor A
# points blue and Sensor B points orange. Add axis labels with units, a title,
# and a legend. Modify the Axes in place and return None.
# Use NumPy-style docstring with Parameters and Returns sections.

def plot_scatter(ax, timestamps, sensor_a, sensor_b):
    """Plot sensor readings versus time as a scatter plot.

    Creates a scatter plot on the provided Axes object showing temperature
    readings from two sensors over time. Sensor A points are displayed in blue
    and Sensor B points in orange, with appropriate labels, title, and legend.

    Parameters
    ----------
    ax : matplotlib.axes.Axes
        The Axes object to plot on. Modified in place.
    timestamps : ndarray
        Array of timestamps in seconds, shape (n,).
    sensor_a : ndarray
        Temperature readings from Sensor A in degrees Celsius, shape (n,).
    sensor_b : ndarray
        Temperature readings from Sensor B in degrees Celsius, shape (n,).

    Returns
    -------
    None
        Modifies the Axes object in place.
    """
    ax.scatter(timestamps, sensor_a, color='tab:blue', alpha=0.7, s=35,
               label='Sensor A')
    ax.scatter(timestamps, sensor_b, color='tab:orange', alpha=0.7, s=35,
               label='Sensor B')
    ax.set_xlabel('Time (s)')
    ax.set_ylabel('Temperature (°C)')
    ax.set_title('Sensor Temperatures vs Time')
    ax.legend()
    ax.grid(True, linestyle='--', alpha=0.5)