# 35_ChatSystem.py
# Description: Demonstrates a chat system using OOP concepts with users, messages, and chat room history
# Author: Kushal Karre
# Date: 2026-12-25

'''
Let's create a Chat System using OOPs concepts. We have to create classes:
• User
• Message
• ChatRoom
And we have to implement functions:
• sending messages
• viewing chat history
• user joining and leaving the chatroom
'''


class Message :

    def __init__(self, username, user_id, content):
        self.username = username
        self.user_id = user_id
        self.content = content

    def __str__(self):
        return f"{self.username}: {self.content}"

class ChatRoom :

    def __init__(self, name):
        self.name = name
        self.list_users = []
        self.list_msgs = []

    def add_user(self, user):
        if user not in self.list_users:
            self.list_users.append(user)
            print(f"{user.username} joined {self.name}")

    def remove_user(self, user):
        if user in self.list_users:
            self.list_users.remove(user)
            print(f"{user.username} left {self.name}")

    def add_msg(self, message):
        self.list_msgs.append(message)

    def viewHistory(self):
        for message in self.list_msgs:
            print(message)
        

class User:
    
    next_user_id = 1

    def __init__(self, username):
        self.username = username
        self.user_id = User.next_user_id
        User.next_user_id += 1

    def join(self, chat_room):
        chat_room.add_user(self)

    def leave(self, chat_room):
        chat_room.remove_user(self)

    def sentmessage(self, chat_room, content):
        if self in chat_room.list_users:
            message = Message(self.username, self.user_id, content)
            chat_room.add_msg(message)
        else:
            print(f"{self.username} must join {chat_room.name} first")


room = ChatRoom("General")
alice = User("Alice")
bob = User("Bob")

alice.join(room)
bob.join(room)
alice.sentmessage(room, "Hello everyone!")
bob.sentmessage(room, "Hi Alice!")

room.viewHistory()
bob.leave(room)







