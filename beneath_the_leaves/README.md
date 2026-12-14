## Beneath the Leaves

The old botanist has always been proud of his greenhouse. It is said to hold plants from every corner of the world, some beautiful, others strange, and a few that perhaps should never have existed.

During your exploration of Sean's island, you stumble upon a photograph of the greenhouse. At first, it seems like an ordinary picture of the overgrown structure, with vines crawling across the glass ceiling and greenery taking over the abandoned pathways.

But something doesn't feel right.

After everything you've discovered on this island, you know better than to take things at face value. Sean has secrets, and perhaps this photograph holds another one.

Take a closer look. Sometimes, the most important things are hidden right beneath the leaves.

### Creating the Challenge :
Convert the flag into its binary representation.
Extract the RGB values of the image pixels.
Replace the Least Significant Bit (LSB) of each RGB channel with the corresponding bit of the flag.
Save the modified pixel data into a new image.
This embeds the flag within the image without producing noticeable visual differences.

### Resolving the Challenge :
Extract the LSB from each RGB channel of the image.
Reconstruct the binary sequence using the extracted bits.
Group the bits into 8-bit bytes.
Convert the resulting binary data into UTF-8 text.
The hidden flag is successfully recovered!
