# ECE 105 Lab 3: Sensor Data Visualization

A Python script that generates synthetic temperature sensor data and produces publication-quality visualizations comparing two sensors over time.

## Installation

1. Activate the `ece105` conda environment:
   ```bash
   conda activate ece105
   ```
   or with mamba:
   ```bash
   mamba activate ece105
   ```

2. Install required dependencies:
   ```bash
   conda install numpy matplotlib
   ```
   or with mamba:
   ```bash
   mamba install numpy matplotlib
   ```

## Usage

Run the script from the command line:
```bash
python generate_plots.py
```

This will generate synthetic temperature readings from two sensors and create visualizations saved to the current directory.

## Example Output

The script produces a combined figure (`sensor_analysis.png`) containing three plots:

1. **Scatter Plot**: Temperature readings vs. time (0-10 seconds) for both sensors, with Sensor A displayed in blue and Sensor B in orange.

2. **Histogram**: Overlaid temperature distributions for both sensors using 30 bins each, with dashed lines marking the mean temperature for each sensor. Sensor A has a mean of 25°C with standard deviation of 3°C, while Sensor B has a mean of 27°C with standard deviation of 4.5°C.

3. **Box Plot**: Side-by-side box plots comparing the temperature ranges and quartiles for both sensors, with a red dashed line showing the overall mean.

All plots are saved at 150 DPI with tight layout for publication quality.

## AI Tools Used and Disclosure

<!-- Add your disclosure here about which AI tools were used to generate or assist with this project -->