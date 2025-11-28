from rest_framework import viewsets, filters
from .models import Task
from .serializers import TaskSerializer


class TaskViewSet(viewsets.ModelViewSet):
    """CRUD viewset for Task model.

    Supports:
    - List / Retrieve / Create / Update / Delete
    - Filtering by `completed` boolean via query param
    - Searching by `title` via `search` query param
    """

    serializer_class = TaskSerializer
    queryset = Task.objects.all()
    filter_backends = [filters.SearchFilter]
    search_fields = ['title']

    def get_queryset(self):
        qs = super().get_queryset()
        completed = self.request.query_params.get('completed')
        if completed is not None:
            val = completed.lower()
            if val in ('true', '1', 'yes'):
                qs = qs.filter(completed=True)
            elif val in ('false', '0', 'no'):
                qs = qs.filter(completed=False)
        return qs
