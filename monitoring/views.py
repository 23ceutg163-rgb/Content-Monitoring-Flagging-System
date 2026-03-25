from django.utils import timezone
from rest_framework import status, viewsets
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Flag, Keyword
from .serializers import FlagSerializer, FlagStatusUpdateSerializer, KeywordSerializer
from .service import ScanService


class KeywordViewSet(viewsets.ModelViewSet):
	queryset = Keyword.objects.all().order_by('name')
	serializer_class = KeywordSerializer
	http_method_names = ['get', 'post']


class FlagViewSet(viewsets.GenericViewSet):
	queryset = Flag.objects.select_related('keyword', 'content_item').all()
	serializer_class = FlagSerializer
	http_method_names = ['get', 'patch']

	def list(self, request, *args, **kwargs):
		queryset = self._filter_queryset()
		serializer = self.get_serializer(queryset, many=True)
		return Response(serializer.data)

	def partial_update(self, request, *args, **kwargs):
		flag = self.get_object()
		serializer = FlagStatusUpdateSerializer(flag, data=request.data, partial=True)
		serializer.is_valid(raise_exception=True)
		serializer.save(reviewed_at=timezone.now())
		return Response(FlagSerializer(flag).data)

	def _filter_queryset(self):
		queryset = self.get_queryset().order_by('-created_at')
		status_filter = self.request.query_params.get('status')
		if status_filter:
			queryset = queryset.filter(status=status_filter)
		return queryset


class ScanView(APIView):
	def post(self, request):
		result = ScanService().scan()
		return Response(
			{
				'content_items_processed': result.content_items_processed,
				'flags_created': result.flags_created,
				'flags_updated': result.flags_updated,
				'flags_suppressed': result.flags_suppressed,
			},
			status=status.HTTP_200_OK,
		)
