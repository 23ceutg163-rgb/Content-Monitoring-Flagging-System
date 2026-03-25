from django.db import models


class Keyword(models.Model):
	name = models.CharField(max_length=100, unique=True)
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)

	def __str__(self) -> str:
		return self.name


class ContentItem(models.Model):
	title = models.CharField(max_length=255)
	source = models.CharField(max_length=100)
	body = models.TextField()
	external_id = models.CharField(max_length=255, blank=True, null=True)
	last_updated = models.DateTimeField()
	created_at = models.DateTimeField(auto_now_add=True)
	imported_at = models.DateTimeField(auto_now=True)

	class Meta:
		indexes = [
			models.Index(fields=['source', 'external_id']),
		]

	def __str__(self) -> str:
		return f"{self.source}: {self.title}"


class Flag(models.Model):
	STATUS_PENDING = 'pending'
	STATUS_RELEVANT = 'relevant'
	STATUS_IRRELEVANT = 'irrelevant'
	STATUS_CHOICES = [
		(STATUS_PENDING, 'Pending'),
		(STATUS_RELEVANT, 'Relevant'),
		(STATUS_IRRELEVANT, 'Irrelevant'),
	]

	keyword = models.ForeignKey(Keyword, on_delete=models.CASCADE)
	content_item = models.ForeignKey(ContentItem, on_delete=models.CASCADE)
	score = models.PositiveIntegerField()
	status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_PENDING)
	reviewed_by = models.CharField(max_length=255, blank=True, null=True)
	reviewed_at = models.DateTimeField(blank=True, null=True)
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)
	content_last_updated_at_flag_time = models.DateTimeField()

	class Meta:
		constraints = [
			models.UniqueConstraint(
				fields=['keyword', 'content_item'],
				name='unique_keyword_content_flag',
			),
		]
		indexes = [
			models.Index(fields=['status', 'created_at']),
			models.Index(fields=['content_item']),
		]

	def __str__(self) -> str:
		return f"{self.keyword} -> {self.content_item} ({self.score})"
