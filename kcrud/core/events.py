# core/events.py
import asyncio
import logging
from typing import Callable
from fastapi import FastAPI
from consumer import run_consumer

logger = logging.getLogger(__name__)

def create_start_app_handler(app: FastAPI) -> Callable:
    async def start_app() -> None:
        logger.info("🚀 Starting Kafka CRUD Application...")
        # Start Kafka consumer in background task on the running loop
        app.state.consumer_task = asyncio.create_task(run_consumer_async())
        logger.info("✅ Application startup completed")
    return start_app

def create_stop_app_handler(app: FastAPI) -> Callable:
    async def stop_app() -> None:
        logger.info("🛑 Shutting down Kafka CRUD Application...")
        # Cancel background consumer task gracefully
        if hasattr(app.state, "consumer_task"):
            app.state.consumer_task.cancel()
            try:
                await app.state.consumer_task
            except asyncio.CancelledError:
                logger.info("✅ Consumer task cancelled successfully")
        logger.info("✅ Application shutdown completed")
    return stop_app

async def run_consumer_async():
    try:
        loop = asyncio.get_event_loop()
        # run blocking consumer in a thread so it doesn't block the event loop
        await loop.run_in_executor(None, run_consumer)
    except asyncio.CancelledError:
        logger.info("Consumer task was cancelled")
        raise
    except Exception as e:
        logger.error(f"Consumer error: {e}")
        raise