## The Last Transmission

Three days have passed since you first arrived on Sean's island, and the strange discoveries are beginning to make you question everything about your host.

While exploring the island's technical building, you stumble upon an old communication device tucked away in a dusty room. Unlike the rest of Sean's equipment, this one appears to still be operational. A small display flickers, and a series of strange signals seems to be coming from somewhere on the island.

You remember Sean mentioning that the technical building controls the island's electricity and water systems, but perhaps it was also used for something else.

Curiosity gets the better of you, and you manage to capture one of the transmissions. However, the data looks nothing like an ordinary message. It appears to follow a custom communication format, with unfamiliar fields and seemingly meaningless bytes.

Could this be a message from someone else on the island? Or perhaps a warning left behind by someone who discovered Sean's true intentions?

There is only one way to find out.

Study the transmission, understand how the protocol works, and reconstruct the message hidden within the data.

This might be your last chance to receive a warning before it's too late.

### Creating the Challenge
1. Designing the Custom Protocol
The challenge was built around a custom communication protocol implemented using Python.

The objective was to simulate a video transmission between two devices on Sean's island. Instead of transferring the video through a standard protocol, the data is split into packets following a custom format.

Each packet follows this structure:
```
┌────────────┬──────┬──────────────┬──────────┬──────────────────────┐
│ MAGIC      │ TYPE │ SEQUENCE     │ LENGTH   │ PAYLOAD              │
│ 2 bytes    │ 1 B  │ 4 bytes      │ 2 bytes  │ LENGTH bytes         │
└────────────┴──────┴──────────────┴──────────┴──────────────────────┘
     0-1        2       3-6           7-8           9-...
```

The different fields serve the following purposes:

- MAGIC: Identifies packets belonging to our custom protocol.
- TYPE: Indicates the type of packet being transmitted.
- SEQUENCE: Identifies the packet's position in the transmission.
- LENGTH: Specifies the size of the payload in bytes.
- PAYLOAD: Contains the actual video data.
The video is divided into smaller chunks, with each chunk encapsulated inside a packet following this structure.

Once all packets have been generated, the transmission is captured and saved as a .pcap file for analysis.

2. Preparing the Challenge
The resulting packet capture contains the complete video transmission, but the video itself is not directly accessible.

Players must first understand the custom protocol, identify the relevant packets, and reconstruct the original video from their payloads.

### Resolving the Challenge
1. Inspecting the Packet Capture
We start by opening the provided .pcap file using Wireshark.

After inspecting the captured traffic, we identify UDP packets communicating over port 31337.

However, the packet data does not immediately resemble a video file. This suggests that the payload is encapsulated inside our custom protocol.

2. Understanding the Packet Format
By examining the packet structure, we can identify the different fields and determine where the actual data begins.

The first 9 bytes correspond to the protocol header:

Bytes 0–1: Magic identifier.
Byte 2: Packet type.
Bytes 3–6: Sequence number.
Bytes 7–8: Payload length.
Byte 9 onwards: Actual payload.
Therefore, to reconstruct the video, we need to extract the payload from each relevant packet while preserving the correct packet order.

3. Extracting the Packet Data
We can use tshark to extract the UDP packet contents:
```
tshark -r challenge.pcap \
-Y "udp.port == 31337" \
-T fields -e data
```

This gives us the hexadecimal representation of the packet data.

Next, we need to process the extracted data using a Python script:

Parse each packet.
Identify and validate the custom protocol header.
Read the sequence number and payload length.
Extract the payload, skipping the 9-byte header.
Sort the packets using their sequence numbers.
Concatenate the payloads to reconstruct the original video.

4. Recovering the Flag
Once the video has been successfully reconstructed, we can open it and inspect its contents.

While watching the video, we notice that it contains several QR codes.

By decoding these QR codes, we can finally recover the hidden flag.
