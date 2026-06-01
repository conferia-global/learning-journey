import asyncio
from datetime import timedelta
from temporalio import workflow, activity
from temporalio.client import Client
from temporalio.worker import Worker


@activity.defn
async def say_hello(name: str) -> str:
    return f"Hello {name} from Temporal!"


@workflow.defn
class HelloWorkflow:
    @workflow.run
    async def run(self, name: str) -> str:
        return await workflow.execute_activity(
            say_hello, name, start_to_close_timeout=timedelta(seconds=10)
        )


async def main():
    client = await Client.connect("temporal:7233", namespace="default")

    async with Worker(
        client,
        task_queue="hello-queue",
        workflows=[HelloWorkflow],
        activities=[say_hello],
    ):
        result = await client.execute_workflow(
            HelloWorkflow.run,
            "World",
            id="hello-1",
            task_queue="hello-queue",
        )
        print(result)


if __name__ == "__main__":
    asyncio.run(main())
