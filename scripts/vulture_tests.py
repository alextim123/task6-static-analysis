# Эти поля читает сам Mock, а setup_client перед каждым тестом вызывает pytest.
from unittest.mock import Mock
from TestServerClientSystem import TestServerClientSystem

Mock.return_value
Mock.side_effect
TestServerClientSystem.setup_client
