# Task List Application with Rich, Flask, and Streamlit

A comprehensive task management application with three different interfaces: a beautiful CLI using Rich, a web API using Flask, and an interactive web UI using Streamlit.

## Proposed Changes

### Core Module

#### [NEW] [task_manager.py](file:///home/mbranca/Documents/mycode/antigravity/task_list/task_manager.py)

The core task management module that will be shared across all interfaces. This will include:
- **Task data model**: Simple dataclass or dictionary structure with id, title, description, status, priority, created_at, updated_at
- **Storage**: JSON file-based persistence (`tasks.json`)
- **CRUD operations**: 
  - `add_task(title, description, priority)` - Create new task
  - `get_tasks(status=None)` - Retrieve tasks, optionally filtered by status
  - `get_task(task_id)` - Get specific task
  - `update_task(task_id, **kwargs)` - Update task fields
  - `delete_task(task_id)` - Remove task
  - `change_status(task_id, new_status)` - Update task status
- **Task statuses**: "pending", "in-progress", "completed"
- **Priority levels**: "low", "medium", "high"

---

### Rich CLI Interface

#### [MODIFY] [task_list.py](file:///home/mbranca/Documents/mycode/antigravity/task_list/task_list.py)

Transform the empty file into a beautiful CLI application using Rich. Features:
- **Interactive menu**: Main menu with options to view, add, update, delete tasks
- **Rich tables**: Display tasks in formatted tables with color-coded status
- **Panels and layouts**: Use Rich panels for task details
- **Progress indicators**: Color-coded priority (🔴 high, 🟡 medium, 🟢 low)
- **Status indicators**: Emojis for task status (⏳ pending, 🔄 in-progress, ✅ completed)
- **Input prompts**: Rich-styled prompts for user input

---

### Flask Web Interface

#### [NEW] [flask_app.py](file:///home/mbranca/Documents/mycode/antigravity/task_list/flask_app.py)

RESTful API and web interface using Flask. Features:
- **RESTful API endpoints**:
  - `GET /api/tasks` - List all tasks (with optional status filter)
  - `POST /api/tasks` - Create new task
  - `PUT /api/tasks/<id>` - Update task
  - `DELETE /api/tasks/<id>` - Delete task
  - `PATCH /api/tasks/<id>/status` - Update task status
- **Web UI**: Simple HTML interface at `/` to interact with tasks
- **JSON responses**: All API endpoints return JSON
- **Error handling**: Proper HTTP status codes and error messages

#### [NEW] [templates/index.html](file:///home/mbranca/Documents/mycode/antigravity/task_list/templates/index.html)

HTML template for Flask web interface with:
- Task list display
- Forms for adding/editing tasks
- JavaScript for dynamic updates
- Bootstrap styling for responsive design

---

### Streamlit Interface

#### [NEW] [streamlit_app.py](file:///home/mbranca/Documents/mycode/antigravity/task_list/streamlit_app.py)

Interactive web UI using Streamlit. Features:
- **Task dashboard**: Display all tasks with metrics (total, pending, in-progress, completed)
- **Filters**: Filter by status and priority
- **Add task form**: Sidebar form for creating new tasks
- **Task cards**: Expandable sections for each task showing details
- **Status toggle**: Buttons to change task status
- **Delete functionality**: Delete button for each task
- **Visual styling**: Colors and emojis for status and priority
- **Auto-refresh**: Real-time updates when tasks change

---

### Configuration and Dependencies

#### [NEW] [requirements.txt](file:///home/mbranca/Documents/mycode/antigravity/task_list/requirements.txt)

Dependencies for the project:
```
rich>=13.0.0
flask>=3.0.0
streamlit>=1.30.0
```

#### [NEW] [README.md](file:///home/mbranca/Documents/mycode/antigravity/task_list/README.md)

Documentation covering:
- Project overview
- Installation instructions
- Usage guide for each interface (CLI, Flask, Streamlit)
- API documentation for Flask endpoints
- Architecture overview

## Verification Plan

### Automated Tests
1. Run the Rich CLI interface and verify menu navigation
2. Start Flask server and test API endpoints with curl
3. Launch Streamlit app and verify UI functionality

### Manual Verification
1. **Data persistence**: Create tasks in one interface and verify they appear in others
2. **CRUD operations**: Test create, read, update, delete in each interface
3. **Status workflow**: Change task status from pending → in-progress → completed
4. **Filtering**: Verify status and priority filters work correctly
5. **Error handling**: Test edge cases (non-existent task ID, invalid input)
