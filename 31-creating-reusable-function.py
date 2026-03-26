def emoji_conevrter(message):
    words = message.split(" ")
    emoji = {
    ":)": "😀",
    ":(" : "😥"
    }

    output = ""
    for word in words:
        output += emoji.get(word, word) + " "
    return output

message = input(">")
print(emoji_conevrter(message))