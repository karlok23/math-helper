from flask import Flask, render_template, request, jsonify
from math_solver import solve_algebra, solve_basic_math, generate_practice_problem
import json

app = Flask(__name__)
app.config.from_object('config.Config')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/solver', methods=['GET', 'POST'])
def solver():
    if request.method == 'POST':
        problem = request.json.get('problem', '').strip()
        
        if not problem:
            return jsonify({'error': 'Please enter a problem'}), 400
        
        try:
            result = solve_algebra(problem)
            return jsonify(result)
        except Exception as e:
            return jsonify({'error': str(e)}), 400
    
    return render_template('solver.html')

@app.route('/practice', methods=['GET', 'POST'])
def practice():
    if request.method == 'POST':
        action = request.json.get('action')
        
        if action == 'new_problem':
            difficulty = request.json.get('difficulty', 'medium')
            problem = generate_practice_problem(difficulty)
            return jsonify(problem)
        
        elif action == 'check_answer':
            problem = request.json.get('problem')
            user_answer = request.json.get('answer')
            solution = solve_algebra(problem)
            
            is_correct = str(user_answer).strip().lower() == str(solution.get('answer', '')).strip().lower()
            
            return jsonify({
                'correct': is_correct,
                'solution': solution.get('steps', []),
                'answer': solution.get('answer', '')
            })
    
    return render_template('practice.html')

@app.route('/api/solve', methods=['POST'])
def api_solve():
    data = request.get_json()
    problem = data.get('problem', '')
    
    try:
        result = solve_algebra(problem)
        return jsonify(result)
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.errorhandler(404)
def not_found(error):
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_error(error):
    return render_template('500.html'), 500

if __name__ == '__main__':
    app.run(debug=True)