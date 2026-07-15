from runtime.runtime import Runtime
from runtime.event import Event


runtime = Runtime()


def on_voice(event):

    print("Voice Event Received")

    print(event.data)


runtime.dispatcher.subscribe(

    "VOICE_RECEIVED",

    on_voice

)

runtime.publish(

    Event(

        event_type="VOICE_RECEIVED",

        source="Microphone",

        data={

            "text":"Hello sir"

        }

    )

)