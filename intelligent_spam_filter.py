message = "anybody asks me to accept free invite for trial basis of any ai scheme application to use for any purpose"


spam_words = ["free","trial","scheme"]
for word in spam_words:
    if(word in message):
        message = message.replace(word,"****")


print(f"Total characters of new message: {len(message)} ")
print(message)
