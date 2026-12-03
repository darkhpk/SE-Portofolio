import asyncio
import sys
import pytest


class WindowsSelectorPolicy(asyncio.DefaultEventLoopPolicy):
    def new_event_loop(self) -> asyncio.AbstractEventLoop:
        return asyncio.SelectorEventLoop()


@pytest.fixture(scope="session")
def event_loop_policy():
    if sys.platform == "win32":
        return WindowsSelectorPolicy()
    return asyncio.DefaultEventLoopPolicy()