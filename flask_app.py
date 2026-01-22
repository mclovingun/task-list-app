"""
Flask Web API and Interface for Task Manager
RESTful API with HTML frontend
"""
from flask import Flask, request, jsonify, render_template, redirect, url_for
from task_manager import TaskManager
from dataclasses import asdict


app = Flask(__name__)
task_manager = TaskManager()


# API Routes
@app.route('/api/tasks', methods=['GET'])
def api_get_tasks():
    """Get all tasks with optional filtering"""
    status = request.args.get('status')
    priority = request.args.get('priority')
    
    tasks = task_manager.get_tasks(status=status, priority=priority)
    return jsonify({
        'tasks': [asdict(task) for task in tasks],
        'count': len(tasks)
    })


@app.route('/api/tasks/<int:task_id>', methods=['GET'])
def api_get_task(task_id):
    """Get a specific task"""
    task = task_manager.get_task(task_id)
    if task:
        return jsonify(asdict(task))
    return jsonify({'error': 'Task not found'}), 404


@app.route('/api/tasks', methods=['POST'])
def api_create_task():
    """Create a new task"""
    data = request.get_json()
    
    if not data or 'title' not in data:
        return jsonify({'error': 'Title is required'}), 400
    
    task = task_manager.add_task(
        title=data['title'],
        description=data.get('description', ''),
        priority=data.get('priority', 'medium')
    )
    
    return jsonify(asdict(task)), 201


@app.route('/api/tasks/<int:task_id>', methods=['PUT'])
def api_update_task(task_id):
    """Update a task"""
    data = request.get_json()
    
    if not data:
        return jsonify({'error': 'No data provided'}), 400
    
    task = task_manager.update_task(task_id, **data)
    if task:
        return jsonify(asdict(task))
    return jsonify({'error': 'Task not found'}), 404


@app.route('/api/tasks/<int:task_id>', methods=['DELETE'])
def api_delete_task(task_id):
    """Delete a task"""
    if task_manager.delete_task(task_id):
        return jsonify({'message': 'Task deleted successfully'})
    return jsonify({'error': 'Task not found'}), 404


@app.route('/api/tasks/<int:task_id>/status', methods=['PATCH'])
def api_update_status(task_id):
    """Update task status"""
    data = request.get_json()
    
    if not data or 'status' not in data:
        return jsonify({'error': 'Status is required'}), 400
    
    try:
        task = task_manager.change_status(task_id, data['status'])
        if task:
            return jsonify(asdict(task))
        return jsonify({'error': 'Task not found'}), 404
    except ValueError as e:
        return jsonify({'error': str(e)}), 400


@app.route('/api/statistics', methods=['GET'])
def api_get_statistics():
    """Get task statistics"""
    stats = task_manager.get_statistics()
    return jsonify(stats)


# Web UI Routes
@app.route('/')
def index():
    """Main web interface"""
    tasks = task_manager.get_tasks()
    stats = task_manager.get_statistics()
    return render_template('index.html', tasks=tasks, stats=stats)


@app.route('/web/add', methods=['POST'])
def web_add_task():
    """Add task from web form"""
    task_manager.add_task(
        title=request.form.get('title'),
        description=request.form.get('description', ''),
        priority=request.form.get('priority', 'medium')
    )
    return redirect(url_for('index'))


@app.route('/web/update/<int:task_id>', methods=['POST'])
def web_update_task(task_id):
    """Update task from web form"""
    task_manager.update_task(
        task_id,
        title=request.form.get('title'),
        description=request.form.get('description'),
        status=request.form.get('status'),
        priority=request.form.get('priority')
    )
    return redirect(url_for('index'))


@app.route('/web/delete/<int:task_id>', methods=['POST'])
def web_delete_task(task_id):
    """Delete task from web"""
    task_manager.delete_task(task_id)
    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(debug=True, port=5000)
