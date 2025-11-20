"""Helper to start/stop an Appium server using AppiumService from appium-python-client."""
from __future__ import annotations

from typing import Optional

from appium.webdriver.appium_service import AppiumService


class AppiumServerManager:
    """Manage the Appium server lifecycle using AppiumService.

    Usage:
        AppiumServerManager.start_server(host="127.0.0.1", port=4723)
        # ... run tests ...
        AppiumServerManager.stop_server()
    """

    _service: Optional[AppiumService] = None

    @classmethod
    def start_server(
        cls,
        host: str = "127.0.0.1",
        port: int = 4723,
    ) -> AppiumService:
        """Start the Appium server and store it in the class variable.

        Args:
            host: Host to bind Appium to.
            port: Port to bind Appium to.

        Returns:
            The AppiumService instance.
        """
        service = AppiumService()
        service.start(args=["-a", host, "-p", str(port)])
        cls._service = service
        return service

    @classmethod
    def stop_server(cls) -> None:
        """Stop the Appium server if it is running."""
        if cls._service is not None:
            try:
                cls._service.stop()
            except Exception as e:
                print(f"Warning: failed to stop AppiumService: {e}")
            finally:
                cls._service = None

    @classmethod
    def get_service(cls) -> Optional[AppiumService]:
        """Get the current AppiumService instance if one is running."""
        return cls._service

