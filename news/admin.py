from django.contrib import admin

from news.models import NewsArticle, NewsFeedback


@admin.register(NewsArticle)
class NewsArticleAdmin(admin.ModelAdmin):
    list_display = ('title', 'source', 'published_at')
    search_fields = ('title', 'source')


@admin.register(NewsFeedback)
class NewsFeedbackAdmin(admin.ModelAdmin):
    list_display = ('user', 'article', 'rating', 'created_at')
    list_filter = ('rating',)