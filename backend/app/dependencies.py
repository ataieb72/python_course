from app.config import settings
from app.services.content_loader import ContentLoader


def get_content_loader() -> ContentLoader:
    return ContentLoader(settings.content_dir)