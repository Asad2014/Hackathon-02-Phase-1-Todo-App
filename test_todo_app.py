#!/usr/bin/env python3
"""
Simple test script to validate the functionality of the Todo application.
This script tests the core functionality without requiring user interaction.
"""

from task_model import Task, TaskStorage


def test_task_creation():
    """Test basic Task creation"""
    print("Testing Task creation...")
    task = Task(1, "Test task")
    assert task.id == 1
    assert task.description == "Test task"
    assert task.status == "incomplete"
    print("✅ Task creation works correctly")


def test_task_storage():
    """Test TaskStorage functionality"""
    print("\nTesting TaskStorage...")
    storage = TaskStorage()

    # Test initial state
    assert storage.is_empty() == True
    print("✅ Empty storage check works")

    # Test adding a task
    task = storage.add_task("First task")
    assert task.id == 1
    assert task.description == "First task"
    assert task.status == "incomplete"
    print("✅ Task addition works")

    # Test non-empty check
    assert storage.is_empty() == False
    print("✅ Non-empty check works")

    # Test getting all tasks
    tasks = storage.get_all_tasks()
    assert len(tasks) == 1
    assert tasks[0].id == 1
    assert tasks[0].description == "First task"
    print("✅ Get all tasks works")

    # Test getting task by ID
    found_task = storage.get_task_by_id(1)
    assert found_task is not None
    assert found_task.id == 1
    assert found_task.description == "First task"
    print("✅ Get task by ID works")

    # Test updating task
    success = storage.update_task(1, "Updated task")
    assert success == True
    updated_task = storage.get_task_by_id(1)
    assert updated_task.description == "Updated task"
    print("✅ Update task works")

    # Test marking complete/incomplete
    success = storage.mark_complete(1)
    assert success == True
    completed_task = storage.get_task_by_id(1)
    assert completed_task.status == "complete"
    print("✅ Mark complete works")

    success = storage.mark_incomplete(1)
    assert success == True
    incomplete_task = storage.get_task_by_id(1)
    assert incomplete_task.status == "incomplete"
    print("✅ Mark incomplete works")

    # Test ID generation (should be sequential and not reused)
    task2 = storage.add_task("Second task")
    assert task2.id == 2
    print("✅ Sequential ID generation works")

    # Test deletion and ID non-reuse
    success = storage.delete_task(1)
    assert success == True
    assert storage.get_task_by_id(1) is None
    print("✅ Delete task works")

    task3 = storage.add_task("Third task")
    assert task3.id == 3  # Should not reuse ID 1
    print("✅ ID non-reuse works")

    print("✅ All TaskStorage tests passed!")


def run_tests():
    """Run all tests"""
    print("Starting Todo Application tests...\n")

    try:
        test_task_creation()
        test_task_storage()

        print("\n🎉 All tests passed! The application is functioning correctly.")

    except Exception as e:
        print(f"\n❌ Test failed with error: {e}")
        raise


if __name__ == "__main__":
    run_tests()