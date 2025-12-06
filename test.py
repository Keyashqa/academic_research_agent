import asyncio
from google.adk.runners import InMemoryRunner
from academic_research import root_agent


async def main():
    runner = InMemoryRunner(agent=root_agent)

    response = await runner.run_debug(
        "Give me a detailed report of 'Attention is All You Need'"
    )

    print("\n=== FINAL RESULT ===")
    print(response.output)


if __name__ == "__main__":
    asyncio.run(main())
