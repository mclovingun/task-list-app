"""
Streamlit Task List Application
Interactive web-based task management dashboard
"""
import streamlit as st
from task_manager import TaskManager
from datetime import datetime


# Page configuration
st.set_page_config(
    page_title="Task List Manager",
    page_icon="📋",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main {
        padding: 2rem;
    }
    .stButton>button {
        width: 100%;
        border-radius: 10px;
        font-weight: 500;
    }
    .task-card {
        padding: 1.5rem;
        border-radius: 10px;
        margin-bottom: 1rem;
        background-color: white;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
    }
    .metric-card {
        text-align: center;
        padding: 1rem;
        border-radius: 10px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
    }
</style>
""", unsafe_allow_html=True)


def get_status_emoji(status: str) -> str:
    """Get emoji for task status"""
    emojis = {
        "pending": "⏳",
        "in-progress": "🔄",
        "completed": "✅"
    }
    return emojis.get(status, "❓")


def get_priority_emoji(priority: str) -> str:
    """Get emoji for task priority"""
    emojis = {
        "low": "🟢",
        "medium": "🟡",
        "high": "🔴"
    }
    return emojis.get(priority, "⚪")


def get_status_color(status: str) -> str:
    """Get color for task status"""
    colors = {
        "pending": "#FFC107",
        "in-progress": "#2196F3",
        "completed": "#4CAF50"
    }
    return colors.get(status, "#9E9E9E")


def main():
    """Main Streamlit application"""
    # Initialize task manager
    task_manager = TaskManager()
    
    # Header
    st.title("📋 Task List Manager")
    st.markdown("### Manage your tasks efficiently with a beautiful interface")
    
    # Statistics
    stats = task_manager.get_statistics()
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Tasks", stats["total"], delta=None)
    with col2:
        st.metric("⏳ Pending", stats["pending"], delta=None)
    with col3:
        st.metric("🔄 In Progress", stats["in_progress"], delta=None)
    with col4:
        st.metric("✅ Completed", stats["completed"], delta=None)
    
    st.divider()
    
    # Sidebar - Add/Filter Tasks
    with st.sidebar:
        st.header("➕ Add New Task")
        
        with st.form("add_task_form", clear_on_submit=True):
            new_title = st.text_input("Title *", placeholder="Enter task title")
            new_description = st.text_area("Description", placeholder="Enter task description (optional)")
            new_priority = st.selectbox("Priority", ["low", "medium", "high"], index=1)
            
            if st.form_submit_button("Add Task", type="primary"):
                if new_title:
                    task = task_manager.add_task(new_title, new_description, new_priority)
                    st.success(f"✅ Task #{task.id} created!")
                    st.rerun()
                else:
                    st.error("Title is required!")
        
        st.divider()
        
        st.header("🔍 Filters")
        filter_status = st.selectbox(
            "Filter by Status",
            ["All", "pending", "in-progress", "completed"],
            index=0
        )
        
        filter_priority = st.selectbox(
            "Filter by Priority",
            ["All", "low", "medium", "high"],
            index=0
        )
    
    # Get filtered tasks
    status_filter = None if filter_status == "All" else filter_status
    priority_filter = None if filter_priority == "All" else filter_priority
    tasks = task_manager.get_tasks(status=status_filter, priority=priority_filter)
    
    # Main content - Task List
    if not tasks:
        st.info("📝 No tasks found. Create your first task using the sidebar!")
    else:
        st.subheader(f"📝 Tasks ({len(tasks)})")
        
        for task in tasks:
            with st.container():
                col1, col2, col3, col4 = st.columns([3, 2, 2, 2])
                
                with col1:
                    st.markdown(f"### {get_priority_emoji(task.priority)} {task.title}")
                    if task.description:
                        st.markdown(f"*{task.description}*")
                    st.caption(f"ID: #{task.id} | Created: {task.created_at.split('T')[0]}")
                
                with col2:
                    st.markdown(f"**Status:** {get_status_emoji(task.status)} {task.status}")
                    st.markdown(f"**Priority:** {get_priority_emoji(task.priority)} {task.priority}")
                
                with col3:
                    # Status change buttons
                    if task.status != "in-progress":
                        if st.button("🔄 In Progress", key=f"progress_{task.id}"):
                            task_manager.change_status(task.id, "in-progress")
                            st.rerun()
                    
                    if task.status != "completed":
                        if st.button("✅ Complete", key=f"complete_{task.id}"):
                            task_manager.change_status(task.id, "completed")
                            st.rerun()
                    
                    if task.status != "pending":
                        if st.button("⏳ Pending", key=f"pending_{task.id}"):
                            task_manager.change_status(task.id, "pending")
                            st.rerun()
                
                with col4:
                    # Expander for editing
                    with st.expander("✏️ Edit"):
                        with st.form(f"edit_form_{task.id}"):
                            edit_title = st.text_input("Title", value=task.title, key=f"edit_title_{task.id}")
                            edit_desc = st.text_area("Description", value=task.description, key=f"edit_desc_{task.id}")
                            edit_priority = st.selectbox(
                                "Priority",
                                ["low", "medium", "high"],
                                index=["low", "medium", "high"].index(task.priority),
                                key=f"edit_priority_{task.id}"
                            )
                            
                            col_submit, col_delete = st.columns(2)
                            with col_submit:
                                if st.form_submit_button("Update"):
                                    task_manager.update_task(
                                        task.id,
                                        title=edit_title,
                                        description=edit_desc,
                                        priority=edit_priority
                                    )
                                    st.success("Updated!")
                                    st.rerun()
                            
                            with col_delete:
                                if st.form_submit_button("🗑️ Delete", type="secondary"):
                                    task_manager.delete_task(task.id)
                                    st.success("Deleted!")
                                    st.rerun()
                
                st.divider()
    
    # Footer
    st.markdown("---")
    st.markdown(
        "<div style='text-align: center; color: #666;'>"
        "Built with Streamlit 🎈 | Powered by Python 🐍"
        "</div>",
        unsafe_allow_html=True
    )


if __name__ == "__main__":
    main()
