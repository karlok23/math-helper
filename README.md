# Math Helper - Algebra & Math Solver

A Flask-based web application to help middle school, high school, and college students learn and solve algebra and basic math problems.

## Features

✨ **Problem Solver** - Enter any algebra or math problem and get step-by-step solutions
✨ **Practice Mode** - Generate practice problems at different difficulty levels (Easy, Medium, Hard)
✨ **Step-by-Step Explanations** - Understand how to solve problems, not just the answer
✨ **User-Friendly Interface** - Clean, intuitive design for all skill levels

## Tech Stack

- **Backend**: Flask (Python)
- **Frontend**: HTML5, CSS3, JavaScript
- **Math Engine**: SymPy (symbolic mathematics)
- **Server**: Flask development server

## Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Setup

1. Clone the repository:
```bash
git clone https://github.com/karlok23/math-helper.git
cd math-helper
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Run the application:
```bash
python app.py
```

5. Open your browser and go to:
```
http://localhost:5000
```

## Usage

### Solver
1. Navigate to the "Solver" page
2. Enter an algebra problem (e.g., `2x + 5 = 13`)
3. Click "Solve" to see step-by-step solution

### Practice
1. Go to the "Practice" page
2. Select difficulty level (Easy, Medium, Hard)
3. Solve the generated problem
4. Check your answer to see the solution

## Supported Problems

### Linear Equations
- `2x + 5 = 13`
- `x - 3 = 7`

### Quadratic Equations
- `x^2 - 5x + 6 = 0`

### Expression Simplification
- `2x + 3x - 5`
- `(2 + 3) * 4`

### Basic Arithmetic
- `2 + 2`
- `10 / 2`
- `2^3`

## Project Structure

```
math-helper/
├── app.py                 # Main Flask application
├── math_solver.py         # Math solving logic
├── config.py              # Configuration settings
├── requirements.txt       # Python dependencies
├── README.md              # This file
├── .gitignore             # Git ignore rules
├── templates/
│   ├── base.html          # Base template
│   ├── index.html         # Home page
│   ├── solver.html        # Problem solver page
│   └── practice.html      # Practice problems page
└── static/
    ├── css/
    │   └── style.css      # Styling
    └── js/
        └── script.js      # Client-side JavaScript
```

## Contributing

Feel free to fork this project and submit pull requests for any improvements!

## License

MIT License - feel free to use this project for educational purposes.

## Future Features

- User authentication and progress tracking
- More advanced math topics (calculus, trigonometry)
- Graphing and visualization
- Mobile app
- Multi-language support

## Support

For issues or questions, please open a GitHub issue in the repository.