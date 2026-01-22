#!/usr/bin/env python3
"""
Test script to verify task manager functionality
"""
from task_manager import TaskManager
import os

# Clean up any existing test data
if os.path.exists('tasks.json'):
    os.remove('tasks.json')

# Create task manager
tm = TaskManager()

print("🧪 Testing Task Manager Core Functionality\n")

# Test 1: Add tasks
print("✅ Test 1: Creating tasks...")
task1 = tm.add_task("Complete project documentation", "Write comprehensive README", "high")
task2 = tm.add_task("Fix bug in login", "Handle edge case for empty username", "medium")
task3 = tm.add_task("Review pull requests", "", "low")
print(f"   Created tasks: #{task1.id}, #{task2.id}, #{task3.id}")

# Test 2: Get all tasks
print("\n✅ Test 2: Retrieving all tasks...")
all_tasks = tm.get_tasks()
print(f"   Total tasks: {len(all_tasks)}")
assert len(all_tasks) == 3, "Should have 3 tasks"

# Test 3: Get specific task
print("\n✅ Test 3: Retrieving specific task...")
task = tm.get_task(1)
print(f"   Task #1: {task.title}")
assert task.title == "Complete project documentation", "Title should match"

# Test 4: Update task
print("\n✅ Test 4: Updating task...")
updated = tm.update_task(2, status="in-progress", description="Updated description")
print(f"   Task #2 status: {updated.status}")
assert updated.status == "in-progress", "Status should be in-progress"

# Test 5: Change status
print("\n✅ Test 5: Changing task status...")
completed = tm.change_status(1, "completed")
print(f"   Task #1 status: {completed.status}")
assert completed.status == "completed", "Status should be completed"

# Test 6: Filter by status
print("\n✅ Test 6: Filtering by status...")
completed_tasks = tm.get_tasks(status="completed")
print(f"   Completed tasks: {len(completed_tasks)}")
assert len(completed_tasks) == 1, "Should have 1 completed task"

# Test 7: Filter by priority
print("\n✅ Test 7: Filtering by priority...")
high_priority = tm.get_tasks(priority="high")
print(f"   High priority tasks: {len(high_priority)}")
assert len(high_priority) == 1, "Should have 1 high priority task"

# Test 8: Statistics
print("\n✅ Test 8: Getting statistics...")
stats = tm.get_statistics()
print(f"   Stats: {stats}")
assert stats['total'] == 3, "Total should be 3"
assert stats['completed'] == 1, "Completed should be 1"
assert stats['in_progress'] == 1, "In progress should be 1"
assert stats['pending'] == 1, "Pending should be 1"

# Test 9: Delete task
print("\n✅ Test 9: Deleting task...")
result = tm.delete_task(3)
print(f"   Deleted task #3: {result}")
assert result == True, "Deletion should succeed"
remaining = tm.get_tasks()
print(f"   Remaining tasks: {len(remaining)}")
assert len(remaining) == 2, "Should have 2 tasks remaining"

print("\n🎉 All tests passed! Core functionality verified.\n")

# Display final state
print("📋 Final Task List:")
for task in tm.get_tasks():
    print(f"   #{task.id}: {task.title} [{task.status}] - Priority: {task.priority}")

print("\n✨ Test data created in tasks.json - ready for interface testing!")
