# Write code below 💖
sent_message = 'Hey there! This is a secret message.'

with open('sent_message.txt', 'w+') as file:
  file.write(sent_message)
  file.seek(0)
  original_message= file.read()
  file.seek(0)
  
  unsent_message = 'This message has been unsent.'
  file.write(unsent_message)
  file.truncate(len(unsent_message))
  

print('Original Message:',original_message)
print('Unsent Message:',unsent_message)
