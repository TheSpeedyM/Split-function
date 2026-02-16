with open('codingal.txt', 'w') as file:
    file.write('Hi! I am a Penguin. I am learning to code in Python. I am enjoying it a lot!')
file.close()

with open('codingal.txt', 'r') as file:
    data = file.readlines()
    print('Words in this file are:')
    for line in data:
        words = line.split()
        print(words)
file.close()