import re
import random
from sympy import symbols, solve, expand, simplify, parse_expr
from sympy.parsing.sympy_parser import (
    parse_expr as sp_parse_expr,
    standard_transformations,
    implicit_multiplication_application
)

def solve_algebra(problem):
    """
    Solve algebraic equations and expressions
    Supports: linear equations, quadratic equations, basic arithmetic
    """
    try:
        # Clean the problem
        problem = problem.replace('=', ' = ').replace('^', '**')
        
        # Check if it's an equation (contains =)
        if '=' in problem:
            return solve_equation(problem)
        else:
            return simplify_expression(problem)
    except Exception as e:
        return {
            'error': f'Could not solve: {str(e)}',
            'steps': [],
            'answer': None
        }

def solve_equation(problem):
    """Solve equations of the form: left = right"""
    try:
        parts = problem.split('=')
        if len(parts) != 2:
            raise ValueError("Invalid equation format")
        
        left, right = parts[0].strip(), parts[1].strip()
        
        # Find the variable (usually x)
        x = symbols('x')
        
        # Parse both sides
        transformations = standard_transformations + (implicit_multiplication_application,)
        left_expr = sp_parse_expr(left, transformations=transformations)
        right_expr = sp_parse_expr(right, transformations=transformations)
        
        # Solve for x
        equation = left_expr - right_expr
        solutions = solve(equation, x)
        
        steps = [
            f"Original equation: {left} = {right}",
            f"Move all terms to one side: {equation} = 0",
            f"Solve for x"
        ]
        
        if solutions:
            answer = str(solutions[0])
            steps.append(f"Solution: x = {answer}")
            return {
                'success': True,
                'answer': answer,
                'steps': steps,
                'equation': problem
            }
        else:
            return {
                'success': False,
                'answer': 'No solution found',
                'steps': steps,
                'equation': problem
            }
    except Exception as e:
        return {
            'error': str(e),
            'steps': [],
            'answer': None
        }

def simplify_expression(problem):
    """Simplify mathematical expressions"""
    try:
        transformations = standard_transformations + (implicit_multiplication_application,)
        expr = sp_parse_expr(problem, transformations=transformations)
        simplified = simplify(expr)
        
        steps = [
            f"Original expression: {problem}",
            f"Simplify: {simplified}"
        ]
        
        return {
            'success': True,
            'answer': str(simplified),
            'steps': steps,
            'expression': problem
        }
    except Exception as e:
        return {
            'error': str(e),
            'steps': [],
            'answer': None
        }

def generate_practice_problem(difficulty='medium'):
    """Generate practice problems based on difficulty level"""
    if difficulty == 'easy':
        # Simple addition/subtraction with one variable
        a = random.randint(1, 10)
        b = random.randint(1, 10)
        problem = f"x + {a} = {b}"
        answer = str(b - a)
    
    elif difficulty == 'medium':
        # Linear equations: ax + b = c
        a = random.randint(1, 5)
        b = random.randint(1, 10)
        c = random.randint(10, 50)
        problem = f"{a}x + {b} = {c}"
        answer = str((c - b) // a)
    
    else:  # hard
        # Quadratic or more complex equations
        a = random.randint(1, 3)
        b = random.randint(-10, 10)
        c = random.randint(-20, 20)
        problem = f"{a}x^2 + {b}x + {c} = 0"
        answer = "Solve using quadratic formula"
    
    return {
        'problem': problem,
        'difficulty': difficulty,
        'hint': get_hint(problem, difficulty)
    }

def get_hint(problem, difficulty):
    """Provide hints for problems"""
    hints = {
        'easy': 'Try moving the constant to the other side of the equation.',
        'medium': 'First, move the constant to the right side. Then divide by the coefficient of x.',
        'hard': 'Use the quadratic formula: x = (-b ± √(b² - 4ac)) / 2a'
    }
    return hints.get(difficulty, 'Think about what operations you need to isolate x.')

def solve_basic_math(problem):
    """Solve basic arithmetic problems"""
    try:
        transformations = standard_transformations + (implicit_multiplication_application,)
        result = sp_parse_expr(problem, transformations=transformations)
        answer = simplify(result)
        
        return {
            'success': True,
            'answer': str(answer),
            'problem': problem
        }
    except Exception as e:
        return {
            'error': str(e),
            'answer': None
        }