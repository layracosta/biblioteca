from rest_framework.routers import SimpleRouter
from .views import LeitoresViewSet

router = SimpleRouter()
router.register('leitores', LeitoresViewSet)

urlpatterns = router.urls