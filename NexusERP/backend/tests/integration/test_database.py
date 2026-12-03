import uuid

import pytest
from sqlalchemy import select, text
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from app.modules.system.models import SystemSettings

pytestmark = pytest.mark.integration


async def test_database_connection(db_session: AsyncSession):
    result = await db_session.execute(text("SELECT 1"))

    assert result.scalar_one() == 1


async def test_create_system_settings(db_session: AsyncSession):
    setting = SystemSettings(
        key=f"test_setting_{uuid.uuid4()}",
        value={"enabled": True},
        description="Integration test setting",
    )

    db_session.add(setting)

    await db_session.flush()
    await db_session.refresh(setting)

    assert isinstance(setting.id, uuid.UUID)

    assert setting.created_at is not None
    assert setting.updated_at is not None

    assert setting.value == {"enabled": True}


async def test_read_system_setting(db_session: AsyncSession):
    key = f"test_read_{uuid.uuid4()}"
    setting = SystemSettings(key=key, value="GBP")
    db_session.add(setting)

    await db_session.commit()

    result = await db_session.execute(
        select(SystemSettings).where(SystemSettings.key == key)
    )

    saved_setting = result.scalar_one()

    assert saved_setting.value == "GBP"


async def test_update_system_setting(db_session: AsyncSession):
    setting = SystemSettings(key=f"test_update_{uuid.uuid4()}", value=False)

    db_session.add(setting)

    await db_session.flush()

    setting.value = True

    await db_session.flush()
    await db_session.refresh(setting)

    assert setting.value is True


async def test_delete_system_setting(db_session: AsyncSession):
    setting = SystemSettings(key=f"test_delete_{uuid.uuid4()}", value=100)

    db_session.add(setting)

    await db_session.flush()

    setting_id = setting.id

    await db_session.delete(setting)
    await db_session.flush()

    result = await db_session.execute(
        select(SystemSettings).where(SystemSettings.id == setting_id)
    )

    assert result.scalar_one_or_none() is None


async def test_duplicate_setting_key(db_session: AsyncSession):
    key = f"test_duplicate_{uuid.uuid4()}"
    first_setting = SystemSettings(key=key, value=True)

    db_session.add(first_setting)

    await db_session.commit()

    duplicate = SystemSettings(key=key, value=False)

    db_session.add(duplicate)

    with pytest.raises(IntegrityError):
        await db_session.flush()

    await db_session.rollback()


async def test_transaction_rollback(db_session: AsyncSession):
    key = f"test_rollback_{uuid.uuid4()}"
    setting = SystemSettings(key=key, value=True)

    db_session.add(setting)

    await db_session.flush()
    await db_session.rollback()

    result = await db_session.execute(
        select(SystemSettings).where(SystemSettings.key == key)
    )

    assert result.scalar_one_or_none() is None
