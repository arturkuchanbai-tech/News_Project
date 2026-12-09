import xml.etree.ElementTree as ET

import requests

from django.utils import timezone
from django.utils.dateparse import parse_datetime

from news.models import NewsArticle


GOOGLE_NEWS_URL = 'https://news.google.com/rss/search'


def fetch_news(query='технологии'):
    params = {
        'q': query,
        'hl': 'ru',
        'gl': 'KG',
        'ceid': 'KG:ru',
    }

    try:
        response = requests.get(
            GOOGLE_NEWS_URL,
            params=params,
            timeout=15,
            headers={'User-Agent': 'PersonalCalendar/1.0'}
        )
        response.raise_for_status()

        root = ET.fromstring(response.content)

    except (requests.RequestException, ET.ParseError):
        return 0

    saved_count = 0

    for item in root.findall('.//item'):
        title = item.findtext('title', default='')
        link = item.findtext('link', default='')
        description = item.findtext('description', default='')
        pub_date = item.findtext('pubDate', default='')

        source_element = item.find('source')
        source = (
            source_element.text
            if source_element is not None
            else 'Google News'
        )

        if not title or not link:
            continue

        published_at = None

        if pub_date:
            try:
                from email.utils import parsedate_to_datetime
                published_at = parsedate_to_datetime(pub_date)
            except (TypeError, ValueError):
                published_at = None

        article, created = NewsArticle.objects.update_or_create(
            url=link,
            defaults={
                'title': title,
                'description': description,
                'source': source,
                'published_at': published_at,
            }
        )

        if created:
            saved_count += 1

    return saved_count