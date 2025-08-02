#!/usr/bin/env python3
"""Main entry point for Shadpy MCP server.

This script starts the FastAPI server with the MCP components.
"""

import uvicorn
import argparse
import logging
from pathlib import Path

from shadpy_mcp.server.app import app

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)


def main():
    """Main function to start the server."""
    parser = argparse.ArgumentParser(
        description="Shadpy MCP Server - Python GUI Components via MCP"
    )
    
    parser.add_argument(
        "--host",
        type=str,
        default="localhost",
        help="Host to bind the server to (default: localhost)"
    )
    
    parser.add_argument(
        "--port",
        type=int,
        default=8000,
        help="Port to bind the server to (default: 8000)"
    )
    
    parser.add_argument(
        "--reload",
        action="store_true",
        help="Enable auto-reload for development"
    )
    
    parser.add_argument(
        "--log-level",
        type=str,
        default="info",
        choices=["debug", "info", "warning", "error", "critical"],
        help="Log level (default: info)"
    )
    
    parser.add_argument(
        "--workers",
        type=int,
        default=1,
        help="Number of worker processes (default: 1)"
    )
    
    args = parser.parse_args()
    
    # Set log level
    log_level = getattr(logging, args.log_level.upper())
    logging.getLogger().setLevel(log_level)
    
    logger.info(f"Starting Shadpy MCP Server on {args.host}:{args.port}")
    logger.info(f"Log level: {args.log_level}")
    logger.info(f"Reload: {args.reload}")
    logger.info(f"Workers: {args.workers}")
    
    # Start the server
    try:
        uvicorn.run(
            "shadpy_mcp.server.app:app",
            host=args.host,
            port=args.port,
            reload=args.reload,
            log_level=args.log_level,
            workers=args.workers if not args.reload else 1,  # Reload doesn't work with multiple workers
            access_log=True
        )
    except KeyboardInterrupt:
        logger.info("Server stopped by user")
    except Exception as e:
        logger.error(f"Server error: {e}")
        raise


if __name__ == "__main__":
    main()