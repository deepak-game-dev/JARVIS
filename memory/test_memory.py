from memory.memory_manager import MemoryManager


memory = MemoryManager()

memory.remember(

    "favorite_engine",

    "Unreal Engine"

)

print(

    memory.recall(

        "favorite_engine"

    )

)