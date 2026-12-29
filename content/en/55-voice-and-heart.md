---
where: Broadcast › Connections
icon: Broadcast
keywords: voice recognition say phrase heart rate watch Pulsoid TTS read aloud text to speech Bluetooth
related: 09-interactions, 31-microphone, 54-roulette-and-dice
---
# React to your voice and heart rate

Your avatar reacts when you say a chosen phrase or your heart rate rises. You can also have donations and chat read aloud.

## When you say a phrase {pro} {#voice}

1. In the hotbar, open {icon:Broadcast} Broadcast and [make a rule](09-interactions.md#make) or open one.
2. Under “Triggers”, in “Me”, turn on “Saying a phrase”. The first time, the files needed for voice recognition are downloaded.
3. In “What to say”, type something such as `fireworks`. You can separate several with commas.
4. Say it into the microphone. What was heard appears below.

    ![Saying a phrase](img/g-139.png#3x4)

Very short phrases can be missed. Phrases longer than three syllables work best.

## Show your heart rate {pro} {#heart}

1. Under “Connections”, click the round icon of “Heart rate” to turn it on. Then click its name to open it.
2. Choose how to “Connect with”.
    - “Bluetooth”: Use a heart rate chest strap, or a watch that can broadcast your heart rate.
    - “Pulsoid”: Enter your Pulsoid “Token”. You need a paid Pulsoid plan.
3. Turn on “Show on screen” to display the number. Drag it to move it.

    ![Heart rate on screen](video/g-140.mp4)

To react when your heart rate goes over a number, turn on “Heart rate rises” under “Me” in a rule.

> ℹ️ This feature is for fun. Don't use it to check your health.

## Read donations and chat aloud {#tts}

1. Under “Connections”, click the round icon of “Text to speech” to turn it on. Then click its name to open it.
2. Choose an “Engine”. Windows voices work right away. VoiceVox and OpenAI need to be set up separately.
3. Click “Test” to listen.
4. Under “Auto-read”, turn on “Read donations aloud” or “Read chat aloud”. {pro}

To move the avatar's mouth while it reads, turn on lip sync. Put words you don't want read in the blocked words.

Click “Skip” to pass over what's being read, or “Stop all” to stop everything, including what's waiting.

## If something goes wrong {#trouble}

- Your words aren't recognized: If you see “The microphone is off”, click “Turn on the microphone”.
- No heart rate appears: Check that the watch or sensor isn't connected to another phone.
- The reading voice isn't in your stream: Turn on “Include in stream and recording”.
