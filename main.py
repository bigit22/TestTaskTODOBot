import asyncio

from app.run_polling import main as run_polling_main

if __name__ == "__main__":
    try:
        asyncio.run(run_polling_main())
    except (KeyboardInterrupt, SystemExit):
        exit(1)
