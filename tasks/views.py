import json
import logging
from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.db import connection

logger = logging.getLogger(__name__)


from . import db

# -------------------------
# Template Views
# -------------------------

def task_list(request):
    """Render the task list page."""
    return render(request, "task_list.html")


def add_task(request):
    """Render the add task page."""
    return render(request, "add_task.html")


# -------------------------
# API Views
def get_tasks_api(request):
    """Retrieve all tasks."""
    try:
        tasks = db.fetch_all_tasks()
        return JsonResponse(tasks, safe=False)
    except Exception as e:
        logger.error(f"Error fetching tasks: {str(e)}")
        return JsonResponse({"error": "Failed to fetch tasks"}, status=500)


@csrf_exempt
def create_task_api(request):
    """Create a new task."""
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            title = data.get("title")
            description = data.get("description", "")
            due_date = data.get("due_date")
            status = data.get("status", "Pending")

            if not title:
                return JsonResponse({"error": "Title is required"}, status=400)

            db.create_task(title, description, due_date, status)
            return JsonResponse({"message": "Task Created Successfully"}, status=201)
        except Exception as e:
            logger.error(f"Error creating task: {str(e)}")
            return JsonResponse({"error": "Failed to create task"}, status=500)
    return JsonResponse({"error": "Method not allowed"}, status=405)


@csrf_exempt
def update_task_api(request, task_id):
    """Update an existing task."""
    if request.method in ["PUT", "PATCH"]:
        try:
            data = json.loads(request.body)
            task = db.get_task_by_id(task_id)
            if not task:
                return JsonResponse({"error": "Task not found"}, status=404)

            title = data.get("title", task["title"])
            description = data.get("description", task["description"])
            due_date = data.get("due_date", task["due_date"])
            status = data.get("status", task["status"])

            db.update_task(task_id, title, description, due_date, status)
            return JsonResponse({"message": "Task Updated Successfully"})
        except Exception as e:
            logger.error(f"Error updating task: {str(e)}")
            return JsonResponse({"error": "Failed to update task"}, status=500)
    return JsonResponse({"error": "Method not allowed"}, status=405)


@csrf_exempt
def delete_task_api(request, task_id):
    """Delete a task."""
    if request.method == "DELETE":
        try:
            success = db.delete_task(task_id)
            if not success:
                return JsonResponse({"error": "Task not found"}, status=404)
            return JsonResponse({"message": "Task Deleted Successfully"})
        except Exception as e:
            logger.error(f"Error deleting task: {str(e)}")
            return JsonResponse({"error": "Failed to delete task"}, status=500)
    return JsonResponse({"error": "Method not allowed"}, status=405)