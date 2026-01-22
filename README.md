# 📋 Task List Manager

A comprehensive Python task management application with three different interfaces: Rich CLI, Flask Web API, and Streamlit Web UI.

## ✨ Features

- **Beautiful CLI** with Rich library (colors, tables, interactive menus)
- **RESTful Web API** with Flask (JSON endpoints + web interface)
- **Interactive Dashboard** with Streamlit (real-time updates)
- **Shared Data Storage** - All interfaces use the same JSON database
- **Full CRUD Operations** - Create, Read, Update, Delete tasks
- **Task Statuses** - Pending, In-Progress, Completed
- **Priority Levels** - Low, Medium, High
- **Statistics & Filtering** - Track progress and filter tasks

## 🚀 Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

## 💻 Usage

### Option 1: Rich CLI (Terminal Interface)

Run the beautiful terminal-based interface:

```bash
python task_list.py
```

**Features:**
- 📋 View all tasks in colorful tables
- 🔍 View detailed task information
- 📊 Filter tasks by status
- ➕ Add new tasks
- ✏️ Update existing tasks
- 🗑️ Delete tasks
- Interactive menu navigation

### Option 2: Flask Web API

Start the Flask web server:

```bash
python flask_app.py
```

Then open your browser to `http://localhost:5000`

**API Endpoints:**

- `GET /api/tasks` - List all tasks (optional: `?status=pending&priority=high`)
- `GET /api/tasks/<id>` - Get specific task
- `POST /api/tasks` - Create new task
  ```json
  {
    "title": "Task title",
    "description": "Task description",
    "priority": "medium"
  }
  ```
- `PUT /api/tasks/<id>` - Update task
- `DELETE /api/tasks/<id>` - Delete task
- `PATCH /api/tasks/<id>/status` - Update status
  ```json
  {
    "status": "completed"
  }
  ```
- `GET /api/statistics` - Get task statistics

**Web Interface:**
- Beautiful gradient design
- Statistics dashboard
- Add/Edit/Delete tasks via forms
- Responsive layout

### Option 3: Streamlit Dashboard

Launch the interactive web dashboard:

```bash
streamlit run streamlit_app.py
```

The app will open in your browser automatically (usually `http://localhost:8501`)

**Features:**
- 📊 Real-time statistics dashboard
- 🔍 Filter by status and priority
- ➕ Add tasks via sidebar form
- ✏️ Inline task editing
- 🔄 Quick status toggle buttons
- 🗑️ Delete tasks
- Auto-refresh on changes

## 📁 Project Structure

```
task_list/
├── task_manager.py      # Core task management module (shared)
├── task_list.py         # Rich CLI interface
├── flask_app.py         # Flask web API
├── streamlit_app.py     # Streamlit web UI
├── templates/
│   └── index.html       # Flask HTML template
├── tasks.json           # JSON database (auto-created)
├── requirements.txt     # Python dependencies
└── README.md           # This file
```

## 🎨 Architecture

All three interfaces share the same `TaskManager` class from `task_manager.py`, which handles:
- JSON file-based storage (`tasks.json`)
- CRUD operations
- Task filtering
- Statistics calculation

This ensures that tasks created in one interface are immediately available in all others!

## 📝 Data Model

Each task has the following fields:

```python
{
    "id": 1,                           # Unique identifier
    "title": "Task title",             # Required
    "description": "Task details",     # Optional
    "status": "pending",               # pending | in-progress | completed
    "priority": "medium",              # low | medium | high
    "created_at": "2026-01-21T...",   # ISO timestamp
    "updated_at": "2026-01-21T..."    # ISO timestamp
}
```

## 🔄 Workflow Example

1. **Create tasks** using the Streamlit UI
2. **Update status** via the Rich CLI
3. **View via API** `curl http://localhost:5000/api/tasks`
4. All changes are synchronized through `tasks.json`!

## 🛠️ Development

### Test the API with curl:

```bash
# List all tasks
curl http://localhost:5000/api/tasks

# Create a task
curl -X POST http://localhost:5000/api/tasks \
  -H "Content-Type: application/json" \
  -d '{"title":"Test Task","priority":"high"}'

# Update status
curl -X PATCH http://localhost:5000/api/tasks/1/status \
  -H "Content-Type: application/json" \
  -d '{"status":"completed"}'
```

## 📸 Screenshots

### Rich CLI
Beautiful terminal interface with:
- Color-coded priorities (🔴 high, 🟡 medium, 🟢 low)
- Status emojis (⏳ pending, 🔄 in-progress, ✅ completed)
- Interactive menus

### Flask Web Interface
- Gradient purple background
- Statistics cards
- Task cards with hover effects
- Modal forms for add/edit

### Streamlit Dashboard
- Real-time metrics
- Expandable task cards
- Sidebar filters
- Inline editing

## 📄 License

Free to use and modify!

## 🤝 Contributing

Feel free to enhance this project with additional features like:
- Search functionality
- Due dates and reminders
- Task categories/tags
- User authentication
- Database backend (SQLite, PostgreSQL)
- Export to CSV/JSON

Enjoy managing your tasks! 🎉
